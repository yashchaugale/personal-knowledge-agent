from fastapi import FastAPI
from backend.app.api.routes.health import router as health_router

app = FastAPI(
    title="Personal Knowledge Agent",
    description="An AI agent that remembers and connects your knowledge.",
    version="0.1.0"
)

app.include_router(health_router)


@app.get("/")
def home():
    return {
        "message": "Personal Knowledge Agent is running!",
        "status": "healthy"
    }