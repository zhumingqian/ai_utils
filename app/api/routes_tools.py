from pydantic import BaseModel, Field
from fastapi import APIRouter

from app.core.schemas import ApiResponse, success_response
from app.services.tool_service import tool_service

router = APIRouter(prefix="/tools", tags=["Tools"])


class JsonToolRequest(BaseModel):
    content: str = Field(min_length=1)


class TimeNowRequest(BaseModel):
    timezone: str = Field(default="UTC")


class TimeToTimestampRequest(BaseModel):
    datetime_str: str = Field(min_length=1)
    timezone: str = Field(default="UTC")


class TimeFromTimestampRequest(BaseModel):
    timestamp: int
    timezone: str = Field(default="UTC")


class TextToolRequest(BaseModel):
    content: str = Field(min_length=1)


@router.post("/json/format", response_model=ApiResponse[dict[str, str]])
async def json_format(payload: JsonToolRequest) -> ApiResponse[dict[str, str]]:
    result = tool_service.json_format(payload.content)
    return success_response({"result": result.result})


@router.post("/json/compress", response_model=ApiResponse[dict[str, str]])
async def json_compress(payload: JsonToolRequest) -> ApiResponse[dict[str, str]]:
    result = tool_service.json_compress(payload.content)
    return success_response({"result": result.result})


@router.post("/json/validate", response_model=ApiResponse[dict[str, str]])
async def json_validate(payload: JsonToolRequest) -> ApiResponse[dict[str, str]]:
    result = tool_service.json_validate(payload.content)
    return success_response({"result": result.result})


@router.post("/time/now", response_model=ApiResponse[dict[str, str]])
async def time_now(payload: TimeNowRequest) -> ApiResponse[dict[str, str]]:
    result = tool_service.now(payload.timezone)
    return success_response({"result": result.result})


@router.post("/time/to-timestamp", response_model=ApiResponse[dict[str, int | str]])
async def time_to_timestamp(
    payload: TimeToTimestampRequest,
) -> ApiResponse[dict[str, int | str]]:
    result = tool_service.to_timestamp(payload.datetime_str, payload.timezone)
    return success_response({"result": result.result, "timestamp": result.timestamp or 0})


@router.post("/time/from-timestamp", response_model=ApiResponse[dict[str, int | str]])
async def time_from_timestamp(
    payload: TimeFromTimestampRequest,
) -> ApiResponse[dict[str, int | str]]:
    result = tool_service.from_timestamp(payload.timestamp, payload.timezone)
    return success_response({"result": result.result, "timestamp": result.timestamp or 0})


@router.post("/text/base64-encode", response_model=ApiResponse[dict[str, str]])
async def text_base64_encode(payload: TextToolRequest) -> ApiResponse[dict[str, str]]:
    result = tool_service.base64_encode(payload.content)
    return success_response({"result": result.result})


@router.post("/text/base64-decode", response_model=ApiResponse[dict[str, str]])
async def text_base64_decode(payload: TextToolRequest) -> ApiResponse[dict[str, str]]:
    result = tool_service.base64_decode(payload.content)
    return success_response({"result": result.result})
