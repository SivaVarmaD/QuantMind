from __future__ import annotations

from enum import Enum

import pandas as pd

from quantmind.agents.technical.indicators import (
    validate_ohlcv,
)


class CandlestickPattern(str, Enum):
    DOJI = "DOJI"
    HAMMER = "HAMMER"
    SHOOTING_STAR = "SHOOTING_STAR"
    BULLISH_ENGULFING = "BULLISH_ENGULFING"
    BEARISH_ENGULFING = "BEARISH_ENGULFING"
    NONE = "NONE"


def _body_size(
    candle: pd.Series,
) -> float:
    return abs(
        candle["close"]
        - candle["open"]
    )


def _upper_shadow(
    candle: pd.Series,
) -> float:
    return (
        candle["high"]
        - max(
            candle["open"],
            candle["close"],
        )
    )


def _lower_shadow(
    candle: pd.Series,
) -> float:
    return (
        min(
            candle["open"],
            candle["close"],
        )
        - candle["low"]
    )


def detect_doji(
    candle: pd.Series,
    threshold: float = 0.1,
) -> bool:
    """
    Open and close are nearly equal.
    """

    body = _body_size(
        candle
    )

    total_range = (
        candle["high"]
        - candle["low"]
    )

    if total_range == 0:
        return False

    return (
        body / total_range
        <= threshold
    )


def detect_hammer(
    candle: pd.Series,
) -> bool:
    """
    Small body with long lower shadow.
    """

    body = _body_size(
        candle
    )

    upper = _upper_shadow(
        candle
    )

    lower = _lower_shadow(
        candle
    )

    return (
        lower >= body * 2
        and upper <= body
    )


def detect_shooting_star(
    candle: pd.Series,
) -> bool:
    """
    Small body with long upper shadow.
    """

    body = _body_size(
        candle
    )

    upper = _upper_shadow(
        candle
    )

    lower = _lower_shadow(
        candle
    )

    return (
        upper >= body * 2
        and lower <= body
    )


def detect_bullish_engulfing(
    previous: pd.Series,
    current: pd.Series,
) -> bool:
    """
    Bullish reversal pattern.
    """

    previous_bearish = (
        previous["close"]
        < previous["open"]
    )

    current_bullish = (
        current["close"]
        > current["open"]
    )

    engulfing = (
        current["open"]
        <= previous["close"]
        and current["close"]
        >= previous["open"]
    )

    return (
        previous_bearish
        and current_bullish
        and engulfing
    )


def detect_bearish_engulfing(
    previous: pd.Series,
    current: pd.Series,
) -> bool:
    """
    Bearish reversal pattern.
    """

    previous_bullish = (
        previous["close"]
        > previous["open"]
    )

    current_bearish = (
        current["close"]
        < current["open"]
    )

    engulfing = (
        current["open"]
        >= previous["close"]
        and current["close"]
        <= previous["open"]
    )

    return (
        previous_bullish
        and current_bearish
        and engulfing
    )


def detect_latest_pattern(
    data: pd.DataFrame,
) -> CandlestickPattern:
    """
    Detect the latest candlestick
    pattern from OHLCV data.
    """

    validate_ohlcv(data)

    if len(data) < 2:
        return (
            CandlestickPattern.NONE
        )

    current = data.iloc[-1]

    previous = data.iloc[-2]

    if detect_bullish_engulfing(
        previous,
        current,
    ):
        return (
            CandlestickPattern
            .BULLISH_ENGULFING
        )

    if detect_bearish_engulfing(
        previous,
        current,
    ):
        return (
            CandlestickPattern
            .BEARISH_ENGULFING
        )

    if detect_hammer(
        current,
    ):
        return (
            CandlestickPattern
            .HAMMER
        )

    if detect_shooting_star(
        current,
    ):
        return (
            CandlestickPattern
            .SHOOTING_STAR
        )

    if detect_doji(
        current,
    ):
        return (
            CandlestickPattern.DOJI
        )

    return (
        CandlestickPattern.NONE
    )
