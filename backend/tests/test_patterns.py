import pandas as pd

from quantmind.agents.technical.patterns import (
    CandlestickPattern,
    detect_bearish_engulfing,
    detect_bullish_engulfing,
    detect_doji,
    detect_hammer,
    detect_latest_pattern,
)


def test_detect_doji():

    candle = pd.Series(
        {
            "open": 100,
            "high": 105,
            "low": 95,
            "close": 100.2,
        }
    )

    assert (
        bool(detect_doji(
            candle,
        ))
        is True
    )


def test_detect_hammer():

    candle = pd.Series(
        {
            "open": 100,
            "high": 102,
            "low": 90,
            "close": 101,
        }
    )

    assert (
        bool(detect_hammer(
            candle,
        ))
        is True
    )


def test_bullish_engulfing():

    previous = pd.Series(
        {
            "open": 100,
            "close": 95,
        }
    )

    current = pd.Series(
        {
            "open": 94,
            "close": 102,
        }
    )

    assert (
        bool(detect_bullish_engulfing(
            previous,
            current,
        ))
        is True
    )


def test_bearish_engulfing():

    previous = pd.Series(
        {
            "open": 95,
            "close": 100,
        }
    )

    current = pd.Series(
        {
            "open": 101,
            "close": 94,
        }
    )

    assert (
        bool(detect_bearish_engulfing(
            previous,
            current,
        ))
        is True
    )


def test_latest_pattern():

    data = pd.DataFrame(
        {
            "open": [100, 94],
            "high": [102, 103],
            "low": [94, 93],
            "close": [95, 102],
            "volume": [1000, 1000],
        }
    )

    pattern = (
        detect_latest_pattern(
            data,
        )
    )

    assert (
        pattern
        ==
        CandlestickPattern
        .BULLISH_ENGULFING
    )
