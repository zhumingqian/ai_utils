from typing import Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """Unified API response schema."""

    code: int = Field(default=0, description="Business response code")
    message: str = Field(default="success", description="Response message")
    data: T | None = Field(default=None, description="Response payload")


def success_response(data: T | None = None, message: str = "success") -> ApiResponse[T]:
    return ApiResponse(code=0, message=message, data=data)


def error_response(code: int = 500, message: str = "error") -> ApiResponse[None]:
    return ApiResponse(code=code, message=message, data=None)
