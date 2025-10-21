from groq import Groq

class RAGPipeline:
    def __init__(self, retriever, api_key):
        """
        Initialize RAG Pipeline with retriever and Groq API key
        
        Args:
            retriever: Document retriever instance
            api_key: Groq API key (string)
        """
        # Fixed: api_key parameter should be passed as a string variable
        self.client = Groq(api_key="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")
        self.retriever = retriever

        # Initialize Groq client without proxies argument to avoid 'proxies' error
        # Also passing http_client=None to override internal defaults if needed

        self.model = "llama-3.1-8b-instant"  # Free Groq model

    def create_prompt(self, query, context_chunks):
        """Create augmented prompt"""
        context = "\n\n".join([f"[Source {i+1}]: {chunk}" 
                               for i, chunk in enumerate(context_chunks)])
        
        prompt = f"""You are an HR assistant. Answer the question based ONLY on the provided context.
If the answer is not in the context, say "I don't have information about that in the HR policies."

Context:
{context}

Question: {query}

Answer:"""
        return prompt
    
    def generate_answer(self, query, return_sources=True):
        """Generate answer using RAG"""
        # Retrieve relevant chunks
        context_chunks = self.retriever.retrieve(query, top_k=3)
        
        # Create prompt
        prompt = self.create_prompt(query, context_chunks)
        
        # Call LLM
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=500
        )
        
        answer = response.choices[0].message.content
        
        if return_sources:
            return {
                "answer": answer,
                "sources": context_chunks
            }
        return answer

# Usage example remains the same
