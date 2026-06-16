from datetime import datetime
from datetime import timedelta

from quantmind.domain.market import (
    EconomicIndicator,
    NewsArticle,
    OHLCV,
)


def generate_mock_prices(
    symbol: str,
    periods: int = 30,
) -> list[OHLCV]:

    data = []

    base = 100.0

    now = datetime.utcnow()

    for i in range(periods):

        close = base + (i * 0.5)

        candle = OHLCV(
            timestamp=now - timedelta(days=periods - i),
            open=close - 1,
            high=close + 2,
            low=close - 2,
            close=close,
            volume=10000 + (i * 100),
        )

        data.append(candle)

    return data


def generate_mock_news(
    symbol: str,
    limit: int = 10,
) -> list[NewsArticle]:

    return [
        NewsArticle(
            title=f"{symbol} reports strong quarterly growth",
            source="QuantMind News",
            published_at=datetime.utcnow(),
            content=(
                f"Market participants remain optimistic "
                f"about {symbol}."
            ),
        )
        for _ in range(limit)
    ]


def generate_mock_indicator(
    name: str,
) -> EconomicIndicator:

    values = {
        "inflation": 3.2,
        "interest_rate": 4.5,
        "gdp_growth": 2.7,
        "unemployment": 4.1,
    }

    return EconomicIndicator(
        name=name,
        value=values.get(name.lower(), 0.0),
        timestamp=datetime.utcnow(),
    )
