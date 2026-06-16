from __future__ import annotations

import numpy as np
import pandas as pd


REQUIRED_COLUMNS = {
    "open",
    "high",
    "low",
    "close",
    "volume",
}


def validate_ohlcv(
    data: pd.DataFrame,
) -> None:
    """
    Validate that the input dataframe contains the
    required OHLCV columns.

    Raises:
        ValueError: If validation fails.
    """

    if data.empty:
        raise ValueError(
            "Input dataframe is empty."
        )

    missing = (
        REQUIRED_COLUMNS
        - set(data.columns)
    )

    if missing:
        raise ValueError(
            f"Missing OHLCV columns: {missing}"
        )


def simple_moving_average(
    data: pd.DataFrame,
    window: int,
    price_column: str = "close",
) -> pd.Series:
    """
    Compute Simple Moving Average.

    Args:
        data:
            OHLCV dataframe.

        window:
            Rolling lookback period.

        price_column:
            Price column to use.

    Returns:
        pd.Series containing SMA values.
    """

    validate_ohlcv(data)

    if window <= 0:
        raise ValueError(
            "Window must be positive."
        )

    return (
        data[price_column]
        .rolling(window=window)
        .mean()
    )


def exponential_moving_average(
    data: pd.DataFrame,
    span: int,
    price_column: str = "close",
) -> pd.Series:
    """
    Compute Exponential Moving Average.

    Args:
        data:
            OHLCV dataframe.

        span:
            EMA span.

        price_column:
            Price column to use.

    Returns:
        pd.Series containing EMA values.
    """

    validate_ohlcv(data)

    if span <= 0:
        raise ValueError(
            "Span must be positive."
        )

    return (
        data[price_column]
        .ewm(
            span=span,
            adjust=False,
        )
        .mean()
    )


def momentum(
    data: pd.DataFrame,
    period: int = 10,
    price_column: str = "close",
) -> pd.Series:
    """
    Compute momentum indicator.

    Momentum = Close_t - Close_(t-period)

    Args:
        data:
            OHLCV dataframe.

        period:
            Lookback period.

        price_column:
            Price column.

    Returns:
        pd.Series of momentum values.
    """

    validate_ohlcv(data)

    if period <= 0:
        raise ValueError(
            "Period must be positive."
        )

    return (
        data[price_column]
        - data[price_column].shift(period)
    )


def relative_strength_index(
    data: pd.DataFrame,
    period: int = 14,
    price_column: str = "close",
) -> pd.Series:
    """
    Compute Relative Strength Index (RSI).

    RSI ranges from 0 to 100.

    Typical thresholds:
        RSI < 30 → Oversold
        RSI > 70 → Overbought
    """

    validate_ohlcv(data)

    if period <= 0:
        raise ValueError(
            "Period must be positive."
        )

    delta = (
        data[price_column]
        .diff()
    )

    gains = delta.clip(
        lower=0,
    )

    losses = (
        -delta.clip(
            upper=0,
        )
    )

    average_gain = (
        gains.rolling(period)
        .mean()
    )

    average_loss = (
        losses.rolling(period)
        .mean()
    )

    rs = (
        average_gain
        / average_loss.replace(
            0,
            np.nan,
        )
    )

    rsi = (
        100
        - (
            100
            / (1 + rs)
        )
    )

    return rsi.fillna(50)


from dataclasses import dataclass


@dataclass(slots=True)
class MACDResult:
    """
    Container for MACD outputs.
    """

    macd: pd.Series
    signal: pd.Series
    histogram: pd.Series


@dataclass(slots=True)
class BollingerBandsResult:
    """
    Container for Bollinger Band outputs.
    """

    middle_band: pd.Series
    upper_band: pd.Series
    lower_band: pd.Series
    bandwidth: pd.Series


def moving_average_convergence_divergence(
    data: pd.DataFrame,
    fast_period: int = 12,
    slow_period: int = 26,
    signal_period: int = 9,
    price_column: str = "close",
) -> MACDResult:
    """
    Compute MACD indicator.

    MACD = EMA(fast) - EMA(slow)

    Signal = EMA(MACD)

    Histogram = MACD - Signal
    """

    validate_ohlcv(data)

    if (
        fast_period <= 0
        or slow_period <= 0
        or signal_period <= 0
    ):
        raise ValueError(
            "Periods must be positive."
        )

    if fast_period >= slow_period:
        raise ValueError(
            "fast_period must be "
            "smaller than slow_period."
        )

    fast_ema = exponential_moving_average(
        data=data,
        span=fast_period,
        price_column=price_column,
    )

    slow_ema = exponential_moving_average(
        data=data,
        span=slow_period,
        price_column=price_column,
    )

    macd_line = (
        fast_ema - slow_ema
    )

    signal_line = (
        macd_line
        .ewm(
            span=signal_period,
            adjust=False,
        )
        .mean()
    )

    histogram = (
        macd_line - signal_line
    )

    return MACDResult(
        macd=macd_line,
        signal=signal_line,
        histogram=histogram,
    )


def bollinger_bands(
    data: pd.DataFrame,
    window: int = 20,
    num_std: float = 2.0,
    price_column: str = "close",
) -> BollingerBandsResult:
    """
    Compute Bollinger Bands.

    Upper = SMA + kσ
    Lower = SMA - kσ
    """

    validate_ohlcv(data)

    if window <= 0:
        raise ValueError(
            "Window must be positive."
        )

    if num_std <= 0:
        raise ValueError(
            "num_std must be positive."
        )

    middle = simple_moving_average(
        data=data,
        window=window,
        price_column=price_column,
    )

    rolling_std = (
        data[price_column]
        .rolling(window=window)
        .std()
    )

    upper = (
        middle
        + (rolling_std * num_std)
    )

    lower = (
        middle
        - (rolling_std * num_std)
    )

    bandwidth = (
        (upper - lower)
        / middle
    )

    return BollingerBandsResult(
        middle_band=middle,
        upper_band=upper,
        lower_band=lower,
        bandwidth=bandwidth,
    )


def average_true_range(
    data: pd.DataFrame,
    period: int = 14,
) -> pd.Series:
    """
    Compute Average True Range (ATR).

    Measures market volatility.
    """

    validate_ohlcv(data)

    if period <= 0:
        raise ValueError(
            "Period must be positive."
        )

    high = data["high"]

    low = data["low"]

    previous_close = (
        data["close"]
        .shift(1)
    )

    true_range = pd.concat(
        [
            high - low,
            (high - previous_close).abs(),
            (low - previous_close).abs(),
        ],
        axis=1,
    ).max(axis=1)

    atr = (
        true_range
        .rolling(window=period)
        .mean()
    )

    return atr


def macd_bullish_crossover(
    macd_result: MACDResult,
) -> pd.Series:
    """
    Identify bullish MACD crossovers.
    """

    previous_macd = (
        macd_result.macd.shift(1)
    )

    previous_signal = (
        macd_result.signal.shift(1)
    )

    return (
        (macd_result.macd
         > macd_result.signal)
        &
        (previous_macd
         <= previous_signal)
    )


def macd_bearish_crossover(
    macd_result: MACDResult,
) -> pd.Series:
    """
    Identify bearish MACD crossovers.
    """

    previous_macd = (
        macd_result.macd.shift(1)
    )

    previous_signal = (
        macd_result.signal.shift(1)
    )

    return (
        (macd_result.macd
         < macd_result.signal)
        &
        (previous_macd
         >= previous_signal)
    )


def golden_cross(
    short_ma: pd.Series,
    long_ma: pd.Series,
) -> pd.Series:
    """
    Detect golden cross events.

    Short-term MA crossing above
    long-term MA.
    """

    return (
        (short_ma > long_ma)
        &
        (
            short_ma.shift(1)
            <= long_ma.shift(1)
        )
    )


def death_cross(
    short_ma: pd.Series,
    long_ma: pd.Series,
) -> pd.Series:
    """
    Detect death cross events.

    Short-term MA crossing below
    long-term MA.
    """

    return (
        (short_ma < long_ma)
        &
        (
            short_ma.shift(1)
            >= long_ma.shift(1)
        )
    )


def is_overbought(
    rsi: pd.Series,
    threshold: float = 70.0,
) -> pd.Series:
    """
    Identify overbought conditions.
    """

    return rsi > threshold


def is_oversold(
    rsi: pd.Series,
    threshold: float = 30.0,
) -> pd.Series:
    """
    Identify oversold conditions.
    """

    return rsi < threshold


from quantmind.domain.enums import (
    TradingSignal,
)


def price_above_moving_average(
    price: float,
    moving_average: float,
) -> bool:
    """
    Determine whether the latest price
    is trading above the moving average.
    """

    return price > moving_average


def price_below_moving_average(
    price: float,
    moving_average: float,
) -> bool:
    """
    Determine whether the latest price
    is trading below the moving average.
    """

    return price < moving_average


def bollinger_band_signal(
    price: float,
    upper_band: float,
    lower_band: float,
) -> TradingSignal:
    """
    Generate Bollinger Band signals.

    Price > upper band:
        Potential overbought condition.

    Price < lower band:
        Potential oversold condition.
    """

    if price > upper_band:
        return TradingSignal.SELL

    if price < lower_band:
        return TradingSignal.BUY

    return TradingSignal.HOLD


def rsi_signal(
    rsi_value: float,
    overbought_threshold: float = 70.0,
    oversold_threshold: float = 30.0,
) -> TradingSignal:
    """
    Generate RSI-based trading signals.
    """

    if rsi_value >= overbought_threshold:
        return TradingSignal.SELL

    if rsi_value <= oversold_threshold:
        return TradingSignal.BUY

    return TradingSignal.HOLD


def macd_signal(
    macd_value: float,
    signal_value: float,
) -> TradingSignal:
    """
    Generate MACD-based signals.
    """

    if macd_value > signal_value:
        return TradingSignal.BUY

    if macd_value < signal_value:
        return TradingSignal.SELL

    return TradingSignal.HOLD


def momentum_signal(
    momentum_value: float,
) -> TradingSignal:
    """
    Generate momentum-based signals.
    """

    if momentum_value > 0:
        return TradingSignal.BUY

    if momentum_value < 0:
        return TradingSignal.SELL

    return TradingSignal.HOLD


def aggregate_indicator_votes(
    votes: list[TradingSignal],
) -> TradingSignal:
    """
    Aggregate signals from multiple indicators.

    Majority voting approach.
    """

    buy_count = votes.count(
        TradingSignal.BUY
    )

    sell_count = votes.count(
        TradingSignal.SELL
    )

    hold_count = votes.count(
        TradingSignal.HOLD
    )

    if (
        buy_count > sell_count
        and buy_count > hold_count
    ):
        return TradingSignal.BUY

    if (
        sell_count > buy_count
        and sell_count > hold_count
    ):
        return TradingSignal.SELL

    return TradingSignal.HOLD


def indicator_confidence(
    votes: list[TradingSignal],
) -> float:
    """
    Calculate agreement confidence.

    Confidence ranges from 0 to 1.
    """

    if not votes:
        return 0.0

    winning_signal = (
        aggregate_indicator_votes(
            votes
        )
    )

    matching_votes = sum(
        signal == winning_signal
        for signal in votes
    )

    return round(
        matching_votes / len(votes),
        2,
    )


def technical_signal_summary(
    votes: list[TradingSignal],
) -> dict:
    """
    Generate a summary dictionary
    for downstream technical agents.
    """

    recommendation = (
        aggregate_indicator_votes(
            votes
        )
    )

    confidence = (
        indicator_confidence(
            votes
        )
    )

    return {
        "signal": recommendation,
        "confidence": confidence,
        "buy_votes": votes.count(
            TradingSignal.BUY
        ),
        "sell_votes": votes.count(
            TradingSignal.SELL
        ),
        "hold_votes": votes.count(
            TradingSignal.HOLD
        ),
    }


def compute_technical_snapshot(
    data: pd.DataFrame,
) -> dict:
    """
    Compute the latest indicator values
    for an asset.

    This helper is intended for use
    by the Technical Analysis Agent.
    """

    validate_ohlcv(data)

    latest_price = (
        data["close"].iloc[-1]
    )

    sma_20 = simple_moving_average(
        data,
        20,
    ).iloc[-1]

    ema_20 = (
        exponential_moving_average(
            data,
            20,
        )
        .iloc[-1]
    )

    rsi = (
        relative_strength_index(
            data,
            14,
        )
        .iloc[-1]
    )

    momentum_value = (
        momentum(
            data,
            10,
        )
        .iloc[-1]
    )

    macd_result = (
        moving_average_convergence_divergence(
            data
        )
    )

    bb_result = (
        bollinger_bands(
            data
        )
    )

    atr = (
        average_true_range(
            data
        )
        .iloc[-1]
    )

    return {
        "price": latest_price,
        "sma_20": sma_20,
        "ema_20": ema_20,
        "rsi": rsi,
        "momentum": momentum_value,
        "macd": (
            macd_result.macd.iloc[-1]
        ),
        "macd_signal": (
            macd_result.signal.iloc[-1]
        ),
        "bb_upper": (
            bb_result.upper_band.iloc[-1]
        ),
        "bb_lower": (
            bb_result.lower_band.iloc[-1]
        ),
        "atr": atr,
    }


def generate_indicator_votes(
    snapshot: dict,
) -> list[TradingSignal]:
    """
    Convert indicator values into
    discrete trading votes.
    """

    votes = []

    votes.append(
        rsi_signal(
            snapshot["rsi"]
        )
    )

    votes.append(
        macd_signal(
            snapshot["macd"],
            snapshot["macd_signal"],
        )
    )

    votes.append(
        momentum_signal(
            snapshot["momentum"]
        )
    )

    votes.append(
        bollinger_band_signal(
            snapshot["price"],
            snapshot["bb_upper"],
            snapshot["bb_lower"],
        )
    )

    return votes
