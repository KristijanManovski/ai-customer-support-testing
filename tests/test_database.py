from app.database import SessionLocal
from app.models import ChatHistory


def test_database_can_save_and_read_chat():
    db = SessionLocal()

    try:
        test_chat = ChatHistory(
            conversation_id="pytest-db-test",
            user_message="How long do refunds take?",
            assistant_response="Refunds take 5-10 business days."
        )

        db.add(test_chat)
        db.commit()
        db.refresh(test_chat)

        saved_chat = db.query(ChatHistory).filter_by(
            conversation_id="pytest-db-test"
        ).first()

        assert saved_chat is not None
        assert saved_chat.user_message == "How long do refunds take?"
        assert saved_chat.assistant_response == (
            "Refunds take 5-10 business days."
        )

        db.delete(saved_chat)
        db.commit()

    finally:
        db.close()