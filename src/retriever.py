import faiss
import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
import json

class HybridRetriever:
    def __init__(self, embeddings_path):
        """Initialize retriever with FAISS + BM25"""
        # Load embeddings
        with open(embeddings_path, 'r') as f:
            data = json.load(f)
        
        self.chunks = data['chunks']
        embeddings = np.array(data['embeddings']).astype('float32')
        
        # Build FAISS index
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings)
        
        # Build BM25 index
        tokenized_chunks = [chunk.lower().split() for chunk in self.chunks]
        self.bm25 = BM25Okapi(tokenized_chunks)
        
        # Load embedding model for queries
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Simple cache
        self.cache = {}
    
    def retrieve(self, query, top_k=5, use_cache=True):
        """Retrieve most relevant chunks with re-ranking"""
        # Check cache
        if use_cache and query in self.cache:
            print("Cache hit!")
            return self.cache[query]
        
        # FAISS semantic search
        query_embedding = self.model.encode([query]).astype('float32')
        distances, indices = self.index.search(query_embedding, top_k * 2)
        
        # Get candidates
        candidates = [self.chunks[idx] for idx in indices[0]]
        
        # BM25 re-ranking
        query_tokens = query.lower().split()
        bm25_scores = self.bm25.get_scores(query_tokens)
        
        # Combine scores (normalize and average)
        faiss_scores = 1 / (1 + distances[0])  # Convert distance to similarity
        
        combined_scores = []
        for i, idx in enumerate(indices[0]):
            faiss_score = faiss_scores[i]
            bm25_score = bm25_scores[idx]
            combined = (faiss_score + bm25_score) / 2
            combined_scores.append((idx, combined))
        
        # Sort by combined score
        combined_scores.sort(key=lambda x: x[1], reverse=True)
        
        # Get top k
        top_chunks = [self.chunks[idx] for idx, _ in combined_scores[:top_k]]
        
        # Cache result
        if use_cache:
            self.cache[query] = top_chunks
        
        return top_chunks

# Usage
if __name__ == "__main__":
    retriever = HybridRetriever("data/embeddings.json")
    results = retriever.retrieve("What is the leave policy?")
    for i, chunk in enumerate(results):
        print(f"\n--- Result {i+1} ---")
        print(chunk[:200])
