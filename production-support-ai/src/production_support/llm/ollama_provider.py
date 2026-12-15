from ollama import Client

from .base import LLMProviderError


class OllamaProvider:
    def __init__(self, model: str, base_url: str, timeout: float = 120.0) -> None:
        if not model.strip() or not base_url.strip():
            raise ValueError("Ollama model and base URL are required")
        if timeout <= 0:
            raise ValueError("Ollama timeout must be positive")
        self.model = model
        self.client = Client(host=base_url, timeout=timeout)

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        try:
            response = self.client.chat(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                stream=False,
            )
        except Exception as exc:
            raise LLMProviderError("Ollama request failed; check service and model") from exc

        content = response.message.content
        if not isinstance(content, str) or not content.strip():
            raise LLMProviderError("Ollama returned an empty response")
        return content
