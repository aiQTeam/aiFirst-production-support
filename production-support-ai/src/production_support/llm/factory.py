from .base import LLMProvider
from .ollama_provider import OllamaProvider


def create_provider(
    provider_name: str, model: str, base_url: str, timeout: float = 120.0
) -> LLMProvider:
    if provider_name.strip().lower() == "ollama":
        return OllamaProvider(model=model, base_url=base_url, timeout=timeout)
    raise ValueError(f"Unsupported LLM provider: {provider_name}")
