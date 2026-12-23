
from uuid import uuid4

from fastapi import FastAPI, HTTPException

from app.schemas import ChatRequest, ChatResponse
from app.rag_service import get_rag_response

app = FastAPI(
    title="ShopEase AI Customer Support API",
    description="AI-powered customer support backend for ShopEase.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to ShopEase AI Customer Support API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    conversation_id = request.conversation_id or str(uuid4())

    try:
        answer = get_rag_response(request.message)

        return ChatResponse(
            answer=answer,
            conversation_id=conversation_id,
            status="success"
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        ) from error
