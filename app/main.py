
import logging
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import ChatRequest, ChatResponse
from app.rag_service import get_rag_response
from app.database import SessionLocal
from app.models import ChatHistory


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="ShopEase AI Customer Support API",
    description="AI-powered customer support backend for ShopEase.",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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

        with SessionLocal() as db:
            chat_record = ChatHistory(
                conversation_id=conversation_id,
                user_message=request.message,
                assistant_response=answer
            )

            db.add(chat_record)
            db.commit()

        return ChatResponse(
            answer=answer,
            conversation_id=conversation_id,
            status="success"
        )

    except RuntimeError as error:
        logger.error("AI service error: %s", error)

        raise HTTPException(
            status_code=503,
            detail=str(error)
        ) from error

    except Exception:
        logger.exception(
            "Unexpected error while processing chat request."
        )

        raise HTTPException(
            status_code=500,
            detail="An internal server error occurred."
        )
