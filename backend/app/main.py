from fastapi import FastAPI

from backend.app.api.routes.health import router as health_router
from backend.app.api.routes.chat import router as chat_router
from backend.app.core.config import settings
from backend.app.api.routes.documents import router as documents_router

app = FastAPI(
    title=settings.app_name,
    description="An AI agent that remembers and connects your knowledge.",
    version="0.1.0",
    debug=settings.debug
)

app.include_router(health_router)
app.include_router(chat_router)
app.include_router(documents_router)


@app.get("/")
def home():
    return {
        "message": f"{settings.app_name} is running!",
        "status": "healthy",
        "environment": settings.environment
    }