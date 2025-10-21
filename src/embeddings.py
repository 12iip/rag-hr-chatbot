from sentence_transformers import SentenceTransformer
import numpy as np
import json

class EmbeddingGenerator:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        """Initialize embedding model (free and lightweight)"""
        self.model = SentenceTransformer(model_name)
    
    def chunk_text(self, text, chunk_size=500, overlap=50):
        """Split text into overlapping chunks"""
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            chunks.append(chunk)
        
        return chunks
    
    def generate_embeddings(self, chunks):
        """Convert chunks to embeddings"""
        embeddings = self.model.encode(chunks, show_progress_bar=True)
        return embeddings
    
    def save_embeddings(self, chunks, embeddings, output_path):
        """Save chunks and embeddings"""
        data = {
            'chunks': chunks,
            'embeddings': embeddings.tolist()
        }
        with open(output_path, 'w') as f:
            json.dump(data, f)

# Usage
if __name__ == "__main__":
    with open("data/processed_text.txt", 'r') as f:
        text = f.read()
    
    embedder = EmbeddingGenerator()
    chunks = embedder.chunk_text(text)
    embeddings = embedder.generate_embeddings(chunks)
    embedder.save_embeddings(chunks, embeddings, "data/embeddings.json")
    print(f"Created {len(chunks)} chunks with embeddings")
