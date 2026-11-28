from fastapi import APIRouter

from backend.app.schemas.chat import ChatRequest, ChatResponse


router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    return ChatResponse(
        question=request.question,
        answer="This is a placeholder answer from our Personal Knowledge Agent.",
        status="success"
    )