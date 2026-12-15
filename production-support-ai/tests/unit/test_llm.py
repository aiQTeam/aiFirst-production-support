from types import SimpleNamespace
from unittest.mock import patch

import pytest

from production_support.llm.base import LLMProviderError
from production_support.llm.factory import create_provider
from production_support.llm.ollama_provider import OllamaProvider


@pytest.fixture
def client():
    with patch("production_support.llm.ollama_provider.Client") as client_class:
        yield client_class


def test_factory_selects_ollama_and_passes_configuration(client):
    provider = create_provider(" Ollama ", "qwen3:8b", "http://localhost:11434", 30)

    assert isinstance(provider, OllamaProvider)
    client.assert_called_once_with(host="http://localhost:11434", timeout=30)


def test_factory_rejects_unknown_provider():
    with pytest.raises(ValueError, match="Unsupported LLM provider"):
        create_provider("other", "model", "http://localhost:11434")


@pytest.mark.parametrize(
    ("model", "base_url", "timeout"),
    [(" ", "http://localhost:11434", 120), ("model", " ", 120), ("model", "url", 0)],
)
def test_invalid_configuration_is_rejected(client, model, base_url, timeout):
    with pytest.raises(ValueError):
        OllamaProvider(model, base_url, timeout)
    client.assert_not_called()


def test_generate_passes_prompts_and_returns_text(client):
    client.return_value.chat.return_value = SimpleNamespace(
        message=SimpleNamespace(content="Hello!")
    )
    provider = OllamaProvider("model", "http://localhost:11434")

    assert provider.generate("Be helpful", "Hello") == "Hello!"
    client.return_value.chat.assert_called_once_with(
        model="model",
        messages=[
            {"role": "system", "content": "Be helpful"},
            {"role": "user", "content": "Hello"},
        ],
        stream=False,
    )


@pytest.mark.parametrize("content", [None, "", "  "])
def test_generate_rejects_empty_response(client, content):
    client.return_value.chat.return_value = SimpleNamespace(
        message=SimpleNamespace(content=content)
    )
    provider = OllamaProvider("model", "http://localhost:11434")

    with pytest.raises(LLMProviderError, match="empty response"):
        provider.generate("system", "user")


def test_generate_wraps_client_failure(client):
    original = ConnectionError("connection failed")
    client.return_value.chat.side_effect = original
    provider = OllamaProvider("model", "http://localhost:11434")

    with pytest.raises(LLMProviderError, match="Ollama request failed") as error:
        provider.generate("system", "user")
    assert error.value.__cause__ is original
