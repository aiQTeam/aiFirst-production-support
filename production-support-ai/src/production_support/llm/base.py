from typing import Protocol


class LLMProviderError(Exception):
    """The LLM provider could not generate a response."""


class LLMProvider(Protocol):
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        """Return model response text, or raise a provider error."""
        ...
