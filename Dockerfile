FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY src/ ./src/
COPY frontend/ ./frontend/
COPY data/ ./data/

# Expose ports
EXPOSE 8000 8501

# Set environment variables
ENV GROQ_API_KEY=""
ENV API_URL="http://localhost:8000"

# Create startup script
RUN echo '#!/bin/bash\n\
uvicorn src.api:app --host 0.0.0.0 --port 8000 &\n\
streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0\n\
wait' > /app/start.sh && chmod +x /app/start.sh

CMD ["/app/start.sh"]
