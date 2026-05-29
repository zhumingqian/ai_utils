from pydantic import BaseModel, Field
from fastapi import APIRouter

from app.core.ai_client import AIUsage
from app.core.schemas import ApiResponse, success_response
from app.services.ai_service import ai_service

router = APIRouter(prefix="/ai", tags=["AI"])


class AIChatRequest(BaseModel):
    content: str = Field(min_length=1)
    system_prompt: str | None = None
    temperature: float | None = Field(default=None, ge=0, le=2)
    max_tokens: int | None = Field(default=None, gt=0, le=8192)
    timeout: float | None = Field(default=None, gt=0, le=120)


class AISummaryRequest(BaseModel):
    content: str = Field(min_length=1)
    temperature: float | None = Field(default=None, ge=0, le=2)
    max_tokens: int | None = Field(default=None, gt=0, le=8192)
    timeout: float | None = Field(default=None, gt=0, le=120)


class AIGenerateCodeRequest(BaseModel):
    requirement: str = Field(min_length=1)
    language: str = Field(min_length=1)
    temperature: float | None = Field(default=None, ge=0, le=2)
    max_tokens: int | None = Field(default=None, gt=0, le=8192)
    timeout: float | None = Field(default=None, gt=0, le=120)


class AIResponseData(BaseModel):
    content: str
    model: str
    usage: AIUsage
    response_time_ms: int


@router.post("/chat", response_model=ApiResponse[AIResponseData])
async def chat(request: AIChatRequest) -> ApiResponse[AIResponseData]:
    result = await ai_service.chat(
        content=request.content,
        system_prompt=request.system_prompt,
        temperature=request.temperature,
        max_tokens=request.max_tokens,
        timeout=request.timeout,
    )
    return success_response(AIResponseData(**result.model_dump()))


@router.post("/summary", response_model=ApiResponse[AIResponseData])
async def summary(request: AISummaryRequest) -> ApiResponse[AIResponseData]:
    result = await ai_service.summarize(
        content=request.content,
        temperature=request.temperature,
        max_tokens=request.max_tokens,
        timeout=request.timeout,
    )
    return success_response(AIResponseData(**result.model_dump()))


@router.post("/generate-code", response_model=ApiResponse[AIResponseData])
async def generate_code(request: AIGenerateCodeRequest) -> ApiResponse[AIResponseData]:
    result = await ai_service.generate_code(
        requirement=request.requirement,
        language=request.language,
        temperature=request.temperature,
        max_tokens=request.max_tokens,
        timeout=request.timeout,
    )
    return success_response(AIResponseData(**result.model_dump()))
