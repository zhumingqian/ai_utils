from dataclasses import dataclass

from app.core.ai_client import AIChatResult
from app.services.ai_service import ai_service


@dataclass(slots=True)
class DocRequestOptions:
    temperature: float | None = None
    max_tokens: int | None = None
    timeout: float | None = None


class DocService:
    async def generate_report(
        self,
        weekly_work: str,
        problems: str,
        next_plan: str,
        options: DocRequestOptions | None = None,
    ) -> AIChatResult:
        prompt = self._build_report_input(weekly_work, problems, next_plan)
        return await ai_service.generate_report(
            content=prompt,
            temperature=options.temperature if options else None,
            max_tokens=options.max_tokens if options else None,
            timeout=options.timeout if options else None,
        )

    async def summarize(
        self,
        content: str,
        options: DocRequestOptions | None = None,
    ) -> AIChatResult:
        return await ai_service.summarize(
            content=content,
            temperature=options.temperature if options else None,
            max_tokens=options.max_tokens if options else None,
            timeout=options.timeout if options else None,
        )

    async def improve_text(
        self,
        content: str,
        style: str,
        options: DocRequestOptions | None = None,
    ) -> AIChatResult:
        system_prompt = self._build_improve_prompt(style)
        return await ai_service.improve_text(
            content=content,
            system_prompt=system_prompt,
            temperature=options.temperature if options else None,
            max_tokens=options.max_tokens if options else None,
            timeout=options.timeout if options else None,
        )

    def _build_report_input(self, weekly_work: str, problems: str, next_plan: str) -> str:
        return (
            f"本周工作：\n{weekly_work}\n\n"
            f"问题：\n{problems}\n\n"
            f"下周计划：\n{next_plan}"
        )

    def _build_improve_prompt(self, style: str) -> str:
        style_map = {
            "formal": "请将文本优化为正式表达，适合正式场景。",
            "concise": "请将文本优化为简洁表达，删除冗余内容。",
            "report": "请将文本优化为适合工作汇报的风格，条理清晰。",
            "technical": "请将文本优化为技术文档风格，专业、准确、条理清晰。",
        }
        return style_map.get(style, style_map["formal"])


doc_service = DocService()
