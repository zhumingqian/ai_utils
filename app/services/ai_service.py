from pathlib import Path

from app.core.ai_client import AIChatResult, deepseek_client

PROMPT_DIR = Path(__file__).resolve().parents[2] / "prompts"


class AIService:
    """Application AI service for single-turn DeepSeek calls."""

    async def chat(
        self,
        content: str,
        system_prompt: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        timeout: float | None = None,
    ) -> AIChatResult:
        return await deepseek_client.chat(
            user_prompt=content,
            system_prompt=system_prompt,
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=timeout,
        )

    async def summarize(
        self,
        content: str,
        temperature: float | None = None,
        max_tokens: int | None = None,
        timeout: float | None = None,
    ) -> AIChatResult:
        return await self.chat(
            content=content,
            system_prompt=self._load_prompt("summary_prompt.txt"),
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=timeout,
        )

    async def improve_text(
        self,
        content: str,
        system_prompt: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        timeout: float | None = None,
    ) -> AIChatResult:
        prompt = system_prompt or self._load_prompt("improve_prompt.txt")
        return await self.chat(
            content=content,
            system_prompt=prompt,
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=timeout,
        )

    async def generate_code(
        self,
        requirement: str,
        language: str,
        temperature: float | None = None,
        max_tokens: int | None = None,
        timeout: float | None = None,
    ) -> AIChatResult:
        user_prompt = f"编程语言：{language}\n需求：{requirement}"
        return await self.chat(
            content=user_prompt,
            system_prompt=self._load_prompt("code_prompt.txt"),
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=timeout,
        )

    async def generate_report(
        self,
        content: str,
        temperature: float | None = None,
        max_tokens: int | None = None,
        timeout: float | None = None,
    ) -> AIChatResult:
        return await self.chat(
            content=content,
            system_prompt=self._load_prompt("report_prompt.txt"),
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=timeout,
        )

    def _load_prompt(self, filename: str) -> str:
        prompt_path = PROMPT_DIR / filename
        return prompt_path.read_text(encoding="utf-8")


ai_service = AIService()
