from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.rag_pipeline import RAGPipeline
from src.retriever import HybridRetriever
import os

app = FastAPI(title="RAG HR Chatbot API")

# Initialize RAG system
retriever = HybridRetriever("data/embeddings.json")
# FIXED: Pass the environment variable NAME, not the key itself
rag_pipeline = RAGPipeline(retriever, os.getenv("GROQ_API_KEY"))

class Query(BaseModel):
    question: str

class Response(BaseModel):
    answer: str
    sources: list

@app.get("/")
def root():
    return {"message": "RAG HR Chatbot API is running"}

@app.post("/query", response_model=Response)
def query_chatbot(query: Query):
    """Query endpoint that returns answer with sources"""
    try:
        result = rag_pipeline.generate_answer(query.question)
        return Response(
            answer=result['answer'],
            sources=result['sources']
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "healthy"}

# Run with: uvicorn src.api:app --reload