
from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from app.main import app
from app.models import ChatHistory


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_chat_endpoint_returns_answer():
    response = client.post(
        "/chat",
        json={
            "message": "How long do refunds take?",
            "conversation_id": "pytest-refund-test"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "success"
    assert data["conversation_id"] == "pytest-refund-test"
    assert "business days" in data["answer"]
    assert "Sources:" in data["answer"]


def test_chat_endpoint_rejects_empty_message():
    response = client.post(
        "/chat",
        json={
            "message": "",
            "conversation_id": "pytest-empty-test"
        }
    )

    assert response.status_code == 422


@patch("app.main.SessionLocal")
@patch("app.main.get_rag_response")
def test_chat_endpoint_saves_conversation_to_database(
    mock_rag,
    mock_session
):
    mock_rag.return_value = (
        "Refunds take 5-10 business days.\n\n"
        "Sources: faq.md"
    )

    mock_db = MagicMock()
    mock_session.return_value.__enter__.return_value = mock_db

    response = client.post(
        "/chat",
        json={
            "message": "How long do refunds take?",
            "conversation_id": "pytest-save-test"
        }
    )

    assert response.status_code == 200

    saved_record = mock_db.add.call_args.args[0]

    assert isinstance(saved_record, ChatHistory)
    assert saved_record.conversation_id == "pytest-save-test"
    assert saved_record.user_message == "How long do refunds take?"
    assert saved_record.assistant_response == mock_rag.return_value

    mock_db.commit.assert_called_once()


@patch("app.main.SessionLocal")
@patch("app.main.get_rag_response")
def test_chat_endpoint_handles_database_save_error(
    mock_rag,
    mock_session
):
    mock_rag.return_value = "Test AI response."

    mock_db = MagicMock()
    mock_db.commit.side_effect = Exception("Database save failed")

    mock_session.return_value.__enter__.return_value = mock_db

    response = client.post(
        "/chat",
        json={
            "message": "Hello",
            "conversation_id": "pytest-db-error-test"
        }
    )

    assert response.status_code == 500
    assert response.json()["detail"] == (
        "An internal server error occurred."
    )


@patch("app.main.get_rag_response")
def test_chat_endpoint_uses_mocked_ai_response(mock_rag):
    mock_rag.return_value = (
        "Your refund will take 5-10 business days.\n\n"
        "Sources: faq.md"
    )

    response = client.post(
        "/chat",
        json={
            "message": "How long do refunds take?",
            "conversation_id": "pytest-mock-test"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "success"
    assert data["conversation_id"] == "pytest-mock-test"
    assert "business days" in data["answer"]

    mock_rag.assert_called_once_with(
        "How long do refunds take?"
    )


@patch("app.main.get_rag_response")
def test_chat_endpoint_handles_ai_service_error(mock_rag):
    mock_rag.side_effect = RuntimeError(
        "Could not connect to Ollama."
    )

    response = client.post(
        "/chat",
        json={
            "message": "Hello",
            "conversation_id": "pytest-error-test"
        }
    )

    assert response.status_code == 503
    assert response.json()["detail"] == (
        "Could not connect to Ollama."
    )


@patch("app.main.get_rag_response")
def test_chat_endpoint_handles_unexpected_error(mock_rag):
    mock_rag.side_effect = ValueError("Unexpected internal error")

    response = client.post(
        "/chat",
        json={
            "message": "Hello",
            "conversation_id": "pytest-unexpected-error"
        }
    )

    assert response.status_code == 500


def test_chat_endpoint_rejects_message_over_2000_characters():
    response = client.post(
        "/chat",
        json={
            "message": "A" * 2001
        }
    )

    assert response.status_code == 422


def test_chat_endpoint_generates_conversation_id():
    response = client.post(
        "/chat",
        json={
            "message": "Hello"
        }
    )

    assert response.status_code == 200
    assert response.json()["conversation_id"]
