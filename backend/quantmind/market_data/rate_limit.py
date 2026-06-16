import asyncio
import time


class AsyncRateLimiter:

    def __init__(
        self,
        requests_per_second: int,
    ):

        self.interval = 1 / requests_per_second

        self.last_called = 0.0

        self.lock = asyncio.Lock()

    async def acquire(self):

        async with self.lock:

            now = time.monotonic()

            elapsed = now - self.last_called

            wait_time = self.interval - elapsed

            if wait_time > 0:
                await asyncio.sleep(wait_time)

            self.last_called = time.monotonic()
