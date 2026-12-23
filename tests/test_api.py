
from fastapi.testclient import TestClient

from app.main import app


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
    assert "5–10 business days" in data["answer"]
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

