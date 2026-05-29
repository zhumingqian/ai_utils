from pydantic import BaseModel
from fastapi import APIRouter

from app.core.schemas import ApiResponse, success_response
from app.db.mysql import check_mysql_health
from app.db.redis import check_redis_health

router = APIRouter(prefix="/health", tags=["Health"])


class HealthStatus(BaseModel):
    service: str
    mysql: str
    redis: str


@router.get("", response_model=ApiResponse[HealthStatus])
async def health_check() -> ApiResponse[HealthStatus]:
    mysql_ok = await check_mysql_health()
    redis_ok = await check_redis_health()

    status_data = HealthStatus(
        service="ok",
        mysql="ok" if mysql_ok else "error",
        redis="ok" if redis_ok else "error",
    )
    return success_response(status_data)
