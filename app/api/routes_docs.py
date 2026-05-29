from pydantic import BaseModel, Field
from fastapi import APIRouter

from app.core.ai_client import AIUsage
from app.core.schemas import ApiResponse, success_response
from app.services.doc_service import DocRequestOptions, doc_service

router = APIRouter(prefix="/docs", tags=["Docs"])


class DocBaseRequest(BaseModel):
    temperature: float | None = Field(default=None, ge=0, le=2)
    max_tokens: int | None = Field(default=None, gt=0, le=8192)
    timeout: float | None = Field(default=None, gt=0, le=120)


class ReportRequest(DocBaseRequest):
    weekly_work: str = Field(min_length=1)
    problems: str = Field(default="无")
    next_plan: str = Field(min_length=1)


class SummaryRequest(DocBaseRequest):
    content: str = Field(min_length=1)


class ImproveRequest(DocBaseRequest):
    content: str = Field(min_length=1)
    style: str = Field(default="formal")


class DocResponseData(BaseModel):
    content: str
    model: str
    usage: AIUsage
    response_time_ms: int


@router.post("/report", response_model=ApiResponse[DocResponseData])
async def report(request: ReportRequest) -> ApiResponse[DocResponseData]:
    result = await doc_service.generate_report(
        weekly_work=request.weekly_work,
        problems=request.problems,
        next_plan=request.next_plan,
        options=DocRequestOptions(
            temperature=request.temperature,
            max_tokens=request.max_tokens,
            timeout=request.timeout,
        ),
    )
    return success_response(DocResponseData(**result.model_dump()))


@router.post("/summary", response_model=ApiResponse[DocResponseData])
async def summary(request: SummaryRequest) -> ApiResponse[DocResponseData]:
    result = await doc_service.summarize(
        content=request.content,
        options=DocRequestOptions(
            temperature=request.temperature,
            max_tokens=request.max_tokens,
            timeout=request.timeout,
        ),
    )
    return success_response(DocResponseData(**result.model_dump()))


@router.post("/improve", response_model=ApiResponse[DocResponseData])
async def improve(request: ImproveRequest) -> ApiResponse[DocResponseData]:
    result = await doc_service.improve_text(
        content=request.content,
        style=request.style,
        options=DocRequestOptions(
            temperature=request.temperature,
            max_tokens=request.max_tokens,
            timeout=request.timeout,
        ),
    )
    return success_response(DocResponseData(**result.model_dump()))
