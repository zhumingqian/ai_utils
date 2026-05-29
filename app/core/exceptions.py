from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.logger import get_logger
from app.core.schemas import error_response

logger = get_logger(__name__)


class AppException(Exception):
    """Base application exception with unified response metadata."""

    def __init__(self, message: str = "error", code: int = 500) -> None:
        self.code = code
        self.message = message
        super().__init__(message)


def build_error_response(code: int, message: str) -> dict[str, object | None]:
    return error_response(code=code, message=message).model_dump()


def log_exception(request: Request, exc: Exception) -> None:
    logger.exception("Unhandled error: path=%s error=%s", request.url.path, str(exc))


async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
    logger.error("Application error: path=%s code=%s", request.url.path, exc.code)
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=build_error_response(exc.code, exc.message),
    )


async def http_exception_handler(
    request: Request, exc: StarletteHTTPException
) -> JSONResponse:
    logger.warning("HTTP error: path=%s status=%s", request.url.path, exc.status_code)
    return JSONResponse(
        status_code=exc.status_code,
        content=build_error_response(exc.status_code, str(exc.detail)),
    )


async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    logger.warning("Validation error: path=%s errors=%s", request.url.path, exc.errors())
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=build_error_response(422, "request validation failed"),
    )


async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.exception("Unhandled error: path=%s", request.url.path)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=build_error_response(500, "error"),
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(AppException, app_exception_handler)
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, global_exception_handler)
