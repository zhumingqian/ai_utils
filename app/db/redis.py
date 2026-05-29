from typing import Any

from redis.asyncio import ConnectionPool, Redis

from app.core.config import get_settings

_redis_client: Redis | None = None


def get_redis_client() -> Redis:
    global _redis_client

    if _redis_client is None:
        settings = get_settings()
        pool = ConnectionPool.from_url(
            settings.redis_url,
            max_connections=settings.redis_max_connections,
            decode_responses=settings.redis_decode_responses,
        )
        _redis_client = Redis(connection_pool=pool)

    return _redis_client


async def set_cache(key: str, value: str, expire_seconds: int | None = None) -> bool:
    client = get_redis_client()
    return bool(await client.set(name=key, value=value, ex=expire_seconds))


async def get_cache(key: str) -> str | None:
    client = get_redis_client()
    value = await client.get(name=key)
    return value if isinstance(value, str) else None


async def delete_cache(key: str) -> int:
    client = get_redis_client()
    return int(await client.delete(key))


async def push_task(queue_name: str, payload: str) -> int:
    client = get_redis_client()
    return int(await client.rpush(queue_name, payload))


async def pop_task(queue_name: str, timeout: int = 0) -> tuple[str, Any] | None:
    client = get_redis_client()
    result = await client.blpop(queue_name, timeout=timeout)
    return result if isinstance(result, tuple) else None


async def check_redis_health() -> bool:
    try:
        client = get_redis_client()
        return bool(await client.ping())
    except Exception:
        return False


async def close_redis() -> None:
    global _redis_client

    if _redis_client is not None:
        await _redis_client.aclose()
        _redis_client = None
