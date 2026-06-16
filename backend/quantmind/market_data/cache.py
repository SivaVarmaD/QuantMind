import json

import redis.asyncio as redis

from quantmind.config import settings


class RedisCache:

    def __init__(self):

        self.client = redis.from_url(
            settings.redis_url,
            decode_responses=True,
        )

    async def get(self, key: str):

        value = await self.client.get(key)

        if value is None:
            return None

        return json.loads(value)

    async def set(
        self,
        key: str,
        value,
        ttl: int | None = None,
    ):

        await self.client.set(
            key,
            json.dumps(value),
            ex=ttl or settings.cache_ttl_seconds,
        )
