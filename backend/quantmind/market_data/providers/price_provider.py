from quantmind.market_data.base import MarketDataProvider

from quantmind.market_data.providers.mock_provider import (
    generate_mock_prices,
)

from quantmind.market_data.retry import retryable


class PriceHistoryProvider(
    MarketDataProvider,
):

    @retryable
    async def fetch(
        self,
        symbol: str,
    ):

        return generate_mock_prices(
            symbol=symbol,
        )
