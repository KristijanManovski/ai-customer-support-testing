from uuid import uuid4

from fastapi import FastAPI

from app.schemas import ChatRequest, ChatResponse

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

    return ChatResponse(
        answer="Thank you for contacting ShopEase. Our support system is being prepared.",
        conversation_id=conversation_id,
        status="received"
    )