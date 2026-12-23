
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
        return data["response"].strip()

    except requests.exceptions.Timeout:
        raise RuntimeError("The AI model took too long to respond.")

    except requests.exceptions.ConnectionError:
        raise RuntimeError("Could not connect to Ollama. Make sure Ollama is running.")

    except (requests.exceptions.RequestException, KeyError, ValueError) as error:
        raise RuntimeError(f"AI generation failed: {error}") from error

