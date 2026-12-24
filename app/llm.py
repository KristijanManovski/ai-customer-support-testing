
import requests


OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:7b"


def generate_response(prompt: str) -> str:
    """Generate an AI response using the local Ollama model."""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_API_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        data = response.json()
        answer = data["response"].strip()

        if not answer:
            raise RuntimeError(
                "The AI model returned an empty response."
            )

        return answer

    except requests.exceptions.Timeout as error:
        raise RuntimeError(
            "The AI model took too long to respond."
        ) from error

    except requests.exceptions.ConnectionError as error:
        raise RuntimeError(
            "Could not connect to Ollama. Make sure Ollama is running."
        ) from error

    except RuntimeError:
        raise

    except (
        requests.exceptions.RequestException,
        KeyError,
        ValueError,
        AttributeError
    ) as error:
        raise RuntimeError(
            f"AI generation failed: {error}"
        ) from error
