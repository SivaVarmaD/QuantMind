import logging

import pandas as pd

from quantmind.market_data.cache import (
    RedisCache,
)

from quantmind.market_data.providers import (
    EconomicIndicatorProvider,
    NewsProvider,
    PriceHistoryProvider,
)

from quantmind.market_data.rate_limit import (
    AsyncRateLimiter,
)

from quantmind.market_data.validators import (
    validate_price_frame,
)

logger = logging.getLogger(__name__)


class MarketDataService:

    def __init__(self):

        self.cache = RedisCache()

        self.price_provider = (
            PriceHistoryProvider()
        )

        self.news_provider = (
            NewsProvider()
        )

        self.economic_provider = (
            EconomicIndicatorProvider()
        )

        self.rate_limiter = (
            AsyncRateLimiter(
                requests_per_second=5,
            )
        )

    async def get_price_history(
        self,
        symbol: str,
    ):

        cache_key = (
            f"prices:{symbol}"
        )

        cached = await self.cache.get(
            cache_key
        )

        if cached:

            logger.info(
                "Returning cached prices "
                "for %s",
                symbol,
            )

            return cached

        await self.rate_limiter.acquire()

        prices = await (
            self.price_provider.fetch(
                symbol
            )
        )

        frame = pd.DataFrame(
            [
                candle.model_dump()
                for candle in prices
            ]
        )

        validate_price_frame(
            frame
        )

        payload = [
            candle.model_dump(
                mode="json"
            )
            for candle in prices
        ]

        await self.cache.set(
            cache_key,
            payload,
        )

        return payload

    async def get_news(
        self,
        symbol: str,
    ):

        cache_key = (
            f"news:{symbol}"
        )

        cached = await self.cache.get(
            cache_key
        )

        if cached:
            return cached

        await self.rate_limiter.acquire()

        news = await (
            self.news_provider.fetch(
                symbol
            )
        )

        payload = [
            article.model_dump(
                mode="json"
            )
            for article in news
        ]

        await self.cache.set(
            cache_key,
            payload,
        )

        return payload

    async def get_indicator(
        self,
        name: str,
    ):

        cache_key = (
            f"indicator:{name}"
        )

        cached = await self.cache.get(
            cache_key
        )

        if cached:
            return cached

        await self.rate_limiter.acquire()

        indicator = await (
            self.economic_provider.fetch(
                name
            )
        )

        payload = (
            indicator.model_dump(
                mode="json"
            )
        )

        await self.cache.set(
            cache_key,
            payload,
        )

        return payload
