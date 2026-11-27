
from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI(
    title="Personal Knowledge Agent",
    description="An AI agent that remembers and connects your knowledge.",
    version="0.1.0"
)


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Personal Knowledge Agent is running!",
        "status": "healthy"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }
