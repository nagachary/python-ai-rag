from fastapi import FastAPI

app = FastAPI(
    title="Python AI RAG Application",
    description="RAG application using Gemini, FastAPI and PostgreSQL with pgvector",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Python AI RAG Application",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
