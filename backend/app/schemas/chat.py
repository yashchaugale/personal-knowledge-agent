from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        min_length=3,
        max_length=2000,
        description="Question asked by the user"
    )


class ChatResponse(BaseModel):
    question: str
    answer: str
    status: str