from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=2000,
        description="Customer message"
    )
    conversation_id: str | None = Field(
        default=None,
        description="Optional conversation identifier"
    )


class ChatResponse(BaseModel):
    answer: str
    conversation_id: str
    status: str