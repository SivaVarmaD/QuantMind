from datetime import datetime

from quantmind.domain.market import OHLCV


def test_ohlcv_model():

    candle = OHLCV(
        timestamp=datetime.utcnow(),
        open=100,
        high=105,
        low=95,
        close=102,
        volume=5000,
    )

    assert candle.close == 102
