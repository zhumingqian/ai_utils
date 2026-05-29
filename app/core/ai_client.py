import time
from typing import Any

import httpx
from pydantic import BaseModel, Field

from app.core.config import get_settings
from app.core.exceptions import AppException
from app.core.logger import get_logger

logger = get_logger(__name__)


class AIUsage(BaseModel):
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0


class AIChatResult(BaseModel):
    content: str
    model: str
    usage: AIUsage = Field(default_factory=AIUsage)
    response_time_ms: int


class DeepSeekClient:
    """Async DeepSeek API client for single-turn chat completion."""

    def __init__(self) -> None:
        self.settings = get_settings()
        self.base_url = self.settings.deepseek_base_url.rstrip("/")
        self.model = self.settings.deepseek_model

    async def chat(
        self,
        user_prompt: str,
        system_prompt: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        timeout: float | None = None,
    ) -> AIChatResult:
        if not self.settings.deepseek_api_key:
            raise AppException(message="DeepSeek API key is not configured", code=500)

        messages = self._build_messages(user_prompt, system_prompt)
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature or self.settings.ai_temperature,
        }
        if max_tokens is not None:
            payload["max_tokens"] = max_tokens

        request_timeout = timeout or self.settings.ai_timeout_seconds
        start_time = time.perf_counter()

        try:
            async with httpx.AsyncClient(timeout=request_timeout) as client:
                response = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers=self._build_headers(),
                    json=payload,
                )
                response.raise_for_status()
                data = response.json()
        except httpx.TimeoutException as exc:
            logger.error("DeepSeek request timeout: timeout=%s", request_timeout)
            raise AppException(message="AI request timeout", code=504) from exc
        except httpx.HTTPStatusError as exc:
            logger.error(
                "DeepSeek HTTP error: status=%s body=%s",
                exc.response.status_code,
                exc.response.text,
            )
            raise AppException(message="AI service request failed", code=502) from exc
        except httpx.HTTPError as exc:
            logger.error("DeepSeek network error: %s", str(exc))
            raise AppException(message="AI service unavailable", code=502) from exc

        response_time_ms = int((time.perf_counter() - start_time) * 1000)
        result = self._parse_response(data, response_time_ms)
        logger.info(
            "DeepSeek usage: model=%s prompt_tokens=%s completion_tokens=%s "
            "total_tokens=%s response_time_ms=%s",
            result.model,
            result.usage.prompt_tokens,
            result.usage.completion_tokens,
            result.usage.total_tokens,
            result.response_time_ms,
        )
        return result

    def _build_headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.settings.deepseek_api_key}",
            "Content-Type": "application/json",
        }

    def _build_messages(
        self, user_prompt: str, system_prompt: str | None
    ) -> list[dict[str, str]]:
        messages: list[dict[str, str]] = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": user_prompt})
        return messages

    def _parse_response(self, data: dict[str, Any], response_time_ms: int) -> AIChatResult:
        choices = data.get("choices") or []
        if not choices:
            raise AppException(message="AI service returned empty response", code=502)

        message = choices[0].get("message") or {}
        content = message.get("content")
        if not isinstance(content, str):
            raise AppException(message="AI service returned invalid response", code=502)

        usage_data = data.get("usage") or {}
        usage = AIUsage(
            prompt_tokens=int(usage_data.get("prompt_tokens") or 0),
            completion_tokens=int(usage_data.get("completion_tokens") or 0),
            total_tokens=int(usage_data.get("total_tokens") or 0),
        )
        return AIChatResult(
            content=content,
            model=str(data.get("model") or self.model),
            usage=usage,
            response_time_ms=response_time_ms,
        )


deepseek_client = DeepSeekClient()
