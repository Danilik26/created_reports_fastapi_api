import redis.asyncio as redis

from typing import Optional, AsyncGenerator

from server_generetad_reports.core.config_data import settings
from server_generetad_reports.core.exceptions import ServiceUnavailableException


class RedisManager:
    def __init__(self):
        self._redis: Optional[redis.Redis] = None

    async def connect(self) -> None:
        if self._redis is None:
            self._redis = await redis.Redis.from_url(
                settings.redis_url,
                encoding = "utf-8",
                decode_responses = True,
                max_connections = 10
            )
    
    async def close(self) -> None:
        if self._redis:
            await self._redis.close()
            self._redis = None

    async def get_client(self) -> redis.Redis:
        if self._redis is None:
            raise ServiceUnavailableException("Redis")
        return self._redis
    
redis_client = RedisManager()

async def get_redis() -> AsyncGenerator[redis.Redis, None]:
    yield await redis_client.get_client()