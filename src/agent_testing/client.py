from typing import Any

import requests

from .config import Settings, get_settings


class DeepSeekClient:
    """Small wrapper around DeepSeek's Chat Completion endpoint."""

    def __init__(self, settings: Settings | None = None):
        self.settings = settings or get_settings()

    def chat_completion(
        self,
        messages: list[dict[str, str]],
        *,
        temperature: float = 0.2,
        max_tokens: int = 512,
        tools: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        if not messages:
            raise ValueError("messages cannot be empty.")
        if not 0 <= temperature <= 2:
            raise ValueError("temperature must be between 0 and 2.")
        if max_tokens <= 0:
            raise ValueError("max_tokens must be greater than 0.")
        if not self.settings.api_key:
            raise ValueError("DEEPSEEK_API_KEY is required for live API tests.")

        payload: dict[str, Any] = {
            "model": self.settings.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if tools:
            payload["tools"] = tools

        response = requests.post(
            f"{self.settings.base_url.rstrip('/')}/chat/completions",
            headers={
                "Authorization": f"Bearer {self.settings.api_key}",
                "Content-Type": "application/json",
            },
            json=payload,
            timeout=self.settings.timeout,
        )
        response.raise_for_status()
        return response.json()
