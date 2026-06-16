from __future__ import annotations

import time
from collections import defaultdict
from collections import deque
from collections.abc import Callable

from fastapi import HTTPException
from fastapi import Request
from fastapi import status


class RateLimiter:
    """
    Simple in-memory sliding window
    rate limiter.

    Replace with Redis-backed rate
    limiting in production deployments.
    """

    def __init__(
        self,
        requests_per_window: int = 60,
        window_seconds: int = 60,
    ) -> None:

        if requests_per_window <= 0:
            raise ValueError(
                "requests_per_window "
                "must be positive."
            )

        if window_seconds <= 0:
            raise ValueError(
                "window_seconds "
                "must be positive."
            )

        self.requests_per_window = (
            requests_per_window
        )

        self.window_seconds = (
            window_seconds
        )

        self._requests: dict[
            str,
            deque[float],
        ] = defaultdict(deque)

    def allow_request(
        self,
        identifier: str,
    ) -> bool:
        """
        Determine whether the request
        should be permitted.
        """

        now = time.time()

        window_start = (
            now - self.window_seconds
        )

        timestamps = self._requests[
            identifier
        ]

        while (
            timestamps
            and timestamps[0]
            < window_start
        ):

            timestamps.popleft()

        if (
            len(timestamps)
            >= self.requests_per_window
        ):

            return False

        timestamps.append(now)

        return True

    def reset(
        self,
    ) -> None:
        """
        Clear rate limiting state.
        """

        self._requests.clear()


_default_limiter = RateLimiter()


def get_client_identifier(
    request: Request,
) -> str:
    """
    Generate identifier used for
    rate limiting.
    """

    forwarded_for = (
        request.headers.get(
            "X-Forwarded-For",
        )
    )

    if forwarded_for:

        return (
            forwarded_for.split(",")[0]
            .strip()
        )

    if request.client:

        return request.client.host

    return "unknown"


def rate_limit(
    limiter: (
        RateLimiter | None
    ) = None,
) -> Callable:
    """
    FastAPI dependency for applying
    rate limits.
    """

    limiter = (
        limiter
        if limiter is not None
        else _default_limiter
    )

    async def dependency(
        request: Request,
    ) -> None:

        identifier = (
            get_client_identifier(
                request,
            )
        )

        allowed = (
            limiter.allow_request(
                identifier,
            )
        )

        if not allowed:

            raise HTTPException(
                status_code=(
                    status
                    .HTTP_429_TOO_MANY_REQUESTS
                ),
                detail=(
                    "Rate limit exceeded."
                ),
            )

    return dependency
