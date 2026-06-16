from __future__ import annotations

import json
from typing import Any

import redis


class RedisCache:
    """
    Redis-backed cache abstraction for QuantMind.

    Responsibilities:
    - Recommendation caching
    - Market data caching
    - Session storage
    - Lightweight coordination
    """

    def __init__(
        self,
        host: str = "localhost",
        port: int = 6379,
        db: int = 0,
        password: str | None = None,
        decode_responses: bool = True,
    ) -> None:

        self.client = redis.Redis(
            host=host,
            port=port,
            db=db,
            password=password,
            decode_responses=(
                decode_responses
            ),
        )

    def set(
        self,
        key: str,
        value: Any,
        ttl_seconds: (
            int | None
        ) = None,
    ) -> bool:
        """
        Store value in cache.
        """

        serialized = json.dumps(
            value,
        )

        return bool(
            self.client.set(
                name=key,
                value=serialized,
                ex=ttl_seconds,
            )
        )

    def get(
        self,
        key: str,
    ) -> Any | None:
        """
        Retrieve cached value.
        """

        value = self.client.get(
            key,
        )

        if value is None:

            return None

        return json.loads(
            value,
        )

    def delete(
        self,
        key: str,
    ) -> bool:
        """
        Remove cached value.
        """

        return (
            self.client.delete(
                key,
            )
            > 0
        )

    def exists(
        self,
        key: str,
    ) -> bool:
        """
        Determine whether a key exists.
        """

        return bool(
            self.client.exists(
                key,
            )
        )

    def increment(
        self,
        key: str,
        amount: int = 1,
    ) -> int:
        """
        Atomically increment value.
        """

        return int(
            self.client.incr(
                key,
                amount,
            )
        )

    def expire(
        self,
        key: str,
        ttl_seconds: int,
    ) -> bool:
        """
        Update key expiration.
        """

        return bool(
            self.client.expire(
                key,
                ttl_seconds,
            )
        )

    def clear(
        self,
    ) -> None:
        """
        Remove all keys from the
        configured Redis database.
        """

        self.client.flushdb()

    def ping(
        self,
    ) -> bool:
        """
        Verify Redis connectivity.
        """

        return bool(
            self.client.ping()
        )

    def health_check(
        self,
    ) -> dict[str, str]:
        """
        Health endpoint payload.
        """

        try:

            self.ping()

            return {
                "status":
                "healthy",
                "backend":
                "redis",
            }

        except Exception as exc:

            return {
                "status":
                "unhealthy",
                "backend":
                "redis",
                "error":
                str(exc),
            }
