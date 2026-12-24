
import pytest
import requests
from unittest.mock import Mock, patch

from app.llm import generate_response


@patch("app.llm.requests.post")
def test_generate_response_returns_successful_answer(mock_post):
    mock_response = Mock()
    mock_response.json.return_value = {
        "response": "Refunds take 5-10 business days."
    }
    mock_response.raise_for_status.return_value = None
    mock_post.return_value = mock_response

    result = generate_response("How long do refunds take?")

    assert result == "Refunds take 5-10 business days."
    mock_post.assert_called_once()


@patch("app.llm.requests.post")
def test_generate_response_handles_timeout(mock_post):
    mock_post.side_effect = requests.exceptions.Timeout

    with pytest.raises(RuntimeError, match="too long"):
        generate_response("Hello")


@patch("app.llm.requests.post")
def test_generate_response_handles_connection_error(mock_post):
    mock_post.side_effect = requests.exceptions.ConnectionError

    with pytest.raises(RuntimeError, match="Could not connect to Ollama"):
        generate_response("Hello")


@patch("app.llm.requests.post")
def test_generate_response_handles_http_error(mock_post):
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("HTTP 500")
    )
    mock_post.return_value = mock_response

    with pytest.raises(RuntimeError, match="AI generation failed"):
        generate_response("Hello")


@patch("app.llm.requests.post")
def test_generate_response_handles_invalid_json(mock_post):
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.side_effect = ValueError("Invalid JSON")
    mock_post.return_value = mock_response

    with pytest.raises(RuntimeError, match="AI generation failed"):
        generate_response("Hello")


@patch("app.llm.requests.post")
def test_generate_response_handles_missing_response_field(mock_post):
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {}
    mock_post.return_value = mock_response

    with pytest.raises(RuntimeError, match="AI generation failed"):
        generate_response("Hello")


@patch("app.llm.requests.post")
def test_generate_response_handles_empty_answer(mock_post):
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {"response": "   "}
    mock_post.return_value = mock_response

    with pytest.raises(
        RuntimeError,
        match="returned an empty response"
    ):
        generate_response("Hello")

@patch("app.llm.requests.post")
def test_generate_response_handles_non_string_response(mock_post):
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {"response": None}
    mock_post.return_value = mock_response

    with pytest.raises(RuntimeError, match="AI generation failed"):
        generate_response("Hello")