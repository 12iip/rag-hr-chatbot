# 💼 RAG HR Chatbot

AI-powered chatbot for answering HR policy questions using Retrieval-Augmented Generation (RAG). This application combines semantic search with large language models to provide accurate, context-aware answers based on your organization's HR documents.

[![Python](https://img.shields.io/badge/Python-3.10-blue.svg)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 🌟 Features

- **📄 PDF Document Processing**: Automatically extracts and processes text from HR policy PDFs
- **🔍 Hybrid Search**: Combines FAISS vector search with BM25 keyword matching for optimal retrieval
- **💬 Natural Language Q&A**: Uses Groq's Llama 3.1 model for generating human-like responses
- **🎯 Source Attribution**: Every answer includes references to source documents
- **⚡ Query Caching**: Reduces API calls by caching frequently asked questions
- **🐳 Docker Support**: Fully containerized for easy deployment
- **🎨 Interactive UI**: Clean Streamlit interface for seamless user experience
- **🔒 Secure**: Environment variable-based API key management

## 📋 Table of Contents

- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
  - [Local Setup](#local-setup)
  - [Docker Setup](#docker-setup)
- [Usage](#usage)
  - [Processing Documents](#processing-documents)
  - [Running the Application](#running-the-application)
  - [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## 🏗️ Architecture

The RAG HR Chatbot uses a multi-stage pipeline:

1. **Document Ingestion**: Extracts text from PDF files using PyPDF2
2. **Text Processing**: Cleans and chunks text into manageable segments
3. **Embedding Generation**: Converts chunks to vector embeddings using sentence-transformers
4. **Indexing**: Stores embeddings in FAISS for fast similarity search
5. **Retrieval**: Hybrid search combining semantic (FAISS) and keyword (BM25) matching
6. **Generation**: Groq LLM generates contextual answers based on retrieved information


### Technology Stack

- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **Re-ranking**: BM25 (Best Matching 25)
- **LLM**: Groq API (Llama 3.1 8B Instant)
- **Backend**: FastAPI + Uvicorn
- **Frontend**: Streamlit
- **Containerization**: Docker

## 📦 Prerequisites

- Python 3.10 or 3.11 (Python 3.13 not currently supported)
- Git
- Docker (optional, for containerized deployment)
- Groq API key (free - sign up at [console.groq.com](https://console.groq.com))

## 🚀 Installation

### Local Setup

#### 1. Clone the Repository


#### 2. Create Virtual Environment

**Windows:**

**Mac/Linux:**

#### 3. Install Dependencies


**Important**: If you encounter dependency conflicts, use these specific versions:


#### 4. Set Up Environment Variables

**Windows PowerShell:**

**Mac/Linux:**  $env:GROQ_API_KEY="your_groq_api_key_here"

**Mac/Linux:**  $env:GROQ_API_KEY="your_groq_api_key_here"

#### 5. Prepare Your Data

Place your HR policy PDF in the `data/` folder:
mkdir -p data

#### 6. Process Documents and Generate Embeddings

python src/document_processor.py
python src/embeddings.py

text

Expected output:

Extracted 15000 characters
Created 30 chunks with embeddings


### Docker Setup

#### 1. Build Docker Image
docker build -t rag-hr-chatbot .

#### 2. Run Container

docker run -p 8000:8000 -p 8501:8501
-e GROQ_API_KEY="your_groq_api_key_here"
rag-hr-chatbot

#### 3. Push to Docker Hub (Optional)

docker tag rag-hr-chatbot yourusername/rag-hr-chatbot:latest
docker push yourusername/rag-hr-chatbot:latest

## 💻 Usage

### Processing Documents

Before running the chatbot, process your HR documents:

Extract text from PDF
python src/document_processor.py

Generate embeddings
python src/embeddings.py


### Running the Application

#### Start Backend API
uvicorn src.api:app --reload --host 0.0.0.0 --port 8000


The API will be available at `http://localhost:8000`

#### Start Frontend UI

Open a new terminal and run:
streamlit run frontend/app.py

The web interface will open at `http://localhost:8501`

### API Endpoints

#### Health Check
GET http://localhost:8000/health

#### Query Endpoint
POST http://localhost:8000/query
Content-Type: application/json

{
"question": "What is the leave policy?"
}

**Response:**
{
"answer": "The leave policy allows employees...",
"sources": ["Source text 1...", "Source text 2..."]
}

## 📁 Project Structure

rag-hr-chatbot/
├── data/ # Data storage
│ ├── hr_policy.pdf # Input HR policy document
│ ├── processed_text.txt # Cleaned text
│ └── embeddings.json # Generated embeddings
├── src/ # Source code
│ ├── init.py
│ ├── document_processor.py # PDF extraction & cleaning
│ ├── embeddings.py # Embedding generation
│ ├── retriever.py # Hybrid retrieval (FAISS + BM25)
│ ├── rag_pipeline.py # RAG orchestration
│ └── api.py # FastAPI backend
├── frontend/ # Frontend application
│ └── app.py # Streamlit UI
├── tests/ # Unit tests
├── .dockerignore # Docker ignore file
├── .env # Environment variables (not in git)
├── .gitignore # Git ignore file
├── Dockerfile # Docker configuration
├── README.md # This file
└── requirements.txt # Python dependencies

## ⚙️ Configuration

### Environment Variables

- `GROQ_API_KEY`: Your Groq API key (required)
- `API_URL`: Backend API URL (default: `http://localhost:8000`)

### Model Configuration

Edit `src/rag_pipeline.py` to change the LLM model:

self.model = "llama-3.1-8b-instant" # Free Groq model
Alternatives: "llama-3.1-70b-instant", "mixtral-8x7b-32768"

### Retrieval Configuration

Edit `src/retriever.py` to adjust retrieval parameters:

top_k = 5 # Number of chunks to retrieve
chunk_size = 500 # Words per chunk
overlap = 50 # Overlap between chunks

## 🔧 Troubleshooting

### Common Issues

#### 1. **ImportError: cannot import name 'cached_download'**

**Solution**: Downgrade `huggingface-hub`:
pip uninstall huggingface-hub -y
pip install huggingface-hub==0.25.2

#### 2. **FileNotFoundError: data/embeddings.json**

**Solution**: Run document processing scripts first:

#### 2. **FileNotFoundError: data/embeddings.json**

**Solution**: Run document processing scripts first:
python src/document_processor.py
python src/embeddings.py

#### 3. **GroqError: The api_key client option must be set**

**Solution**: Set environment variable:
$env:GROQ_API_KEY="your_key"


#### 4. **TypeError: Client.__init__() got an unexpected keyword argument 'proxies'**

**Solution**: Update `rag_pipeline.py`:
self.client = Groq(api_key=groq_api_key, http_client=None)

Also ensure compatible versions:

### Tested Dependency Configuration


### Tested Dependency Configuration

If you encounter version conflicts, use this tested configuration:

sentence-transformers==2.3.0
transformers==4.33.0
huggingface-hub==0.25.2
httpx==0.24.1
groq==0.3.0
faiss-cpu==1.12.0
langchain==0.1.0
pypdf2==3.0.1
fastapi==0.104.1
uvicorn==0.24.0
streamlit==1.28.0
python-multipart==0.0.6
rank-bm25==0.2.2

## 🔒 Security Notes

- ⚠️ **Never commit API keys to Git**
- Use environment variables or `.env` files for secrets
- Add `.env` to `.gitignore`
- Implement rate limiting in production
- Validate and sanitize all user inputs
- Use HTTPS in production deployments
- Regularly update dependencies for security patches

## 🧪 Testing

Run tests using:
pytest tests/

For coverage report:
pytest --cov=src tests/

## 📊 Performance

- **Average query time**: 2-3 seconds
- **Embedding generation**: ~50 chunks/second
- **Cache hit improvement**: 90% faster response
- **Memory usage**: ~500MB (with embeddings loaded)

## 🚀 Deployment

### Streamlit Community Cloud

1. Push your code to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Add `GROQ_API_KEY` to secrets
5. Deploy!

### Docker Hub

docker tag rag-hr-chatbot yourusername/rag-hr-chatbot:v1.0
docker push yourusername/rag-hr-chatbot:v1.0

### AWS/Azure/GCP

Refer to respective cloud provider documentation for container deployment.

## 🛣️ Roadmap

- [ ] Multi-document support
- [ ] Conversation memory/history
- [ ] User authentication
- [ ] Admin dashboard for document management
- [ ] Speech-to-text interface
- [ ] Multi-language support
- [ ] Fine-tuned embeddings for HR domain
- [ ] Analytics and usage tracking

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please ensure:
- Code follows PEP 8 style guide
- All tests pass
- Documentation is updated
- Commit messages are clear




