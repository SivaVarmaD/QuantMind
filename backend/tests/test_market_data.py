import pytest

from quantmind.market_data.providers.mock_provider import (
    generate_mock_indicator,
    generate_mock_news,
    generate_mock_prices,
)

from quantmind.market_data.validators import (
    validate_price_frame,
)

import pandas as pd


def test_generate_mock_prices():

    prices = generate_mock_prices(
        "AAPL",
        periods=20,
    )

    assert len(prices) == 20

    assert prices[0].close > 0


def test_generate_mock_news():

    news = generate_mock_news(
        "AAPL",
        limit=5,
    )

    assert len(news) == 5

    assert (
        "AAPL"
        in news[0].title
    )


def test_generate_indicator():

    indicator = (
        generate_mock_indicator(
            "inflation"
        )
    )

    assert (
        indicator.value > 0
    )


def test_validate_price_frame():

    frame = pd.DataFrame(
        {
            "open": [1],
            "high": [2],
            "low": [0.5],
            "close": [1.5],
            "volume": [100],
        }
    )

    validate_price_frame(
        frame
    )


def test_invalid_price_frame():

    frame = pd.DataFrame(
        {
            "close": [1],
        }
    )

    with pytest.raises(
        ValueError
    ):

        validate_price_frame(
            frame
        )
