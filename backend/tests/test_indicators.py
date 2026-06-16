import numpy as np
import pandas as pd
import pytest

from quantmind.agents.technical.indicators import (
    aggregate_indicator_votes,
    average_true_range,
    bollinger_band_signal,
    bollinger_bands,
    compute_technical_snapshot,
    death_cross,
    exponential_moving_average,
    generate_indicator_votes,
    golden_cross,
    indicator_confidence,
    is_overbought,
    is_oversold,
    macd_bearish_crossover,
    macd_bullish_crossover,
    momentum,
    momentum_signal,
    moving_average_convergence_divergence,
    price_above_moving_average,
    price_below_moving_average,
    relative_strength_index,
    rsi_signal,
    simple_moving_average,
    technical_signal_summary,
)

from quantmind.domain.enums import TradingSignal


@pytest.fixture
def sample_ohlcv() -> pd.DataFrame:
    """
    Generate deterministic OHLCV data
    for indicator testing.
    """

    periods = 120

    close = np.linspace(
        100,
        160,
        periods,
    )

    data = pd.DataFrame(
        {
            "open": close - 1,
            "high": close + 2,
            "low": close - 2,
            "close": close,
            "volume": np.full(
                periods,
                10000,
            ),
        }
    )

    return data


def test_simple_moving_average(
    sample_ohlcv,
):
    sma = simple_moving_average(
        sample_ohlcv,
        window=20,
    )

    assert len(sma) == len(
        sample_ohlcv
    )

    assert (
        not pd.isna(
            sma.iloc[-1]
        )
    )


def test_invalid_sma_window(
    sample_ohlcv,
):
    with pytest.raises(
        ValueError
    ):
        simple_moving_average(
            sample_ohlcv,
            window=0,
        )


def test_exponential_moving_average(
    sample_ohlcv,
):
    ema = exponential_moving_average(
        sample_ohlcv,
        span=20,
    )

    assert len(ema) == len(
        sample_ohlcv
    )

    assert (
        ema.iloc[-1]
        > 0
    )


def test_invalid_ema_span(
    sample_ohlcv,
):
    with pytest.raises(
        ValueError
    ):
        exponential_moving_average(
            sample_ohlcv,
            span=-5,
        )


def test_momentum(
    sample_ohlcv,
):
    result = momentum(
        sample_ohlcv,
        period=10,
    )

    assert (
        result.iloc[-1]
        > 0
    )


def test_invalid_momentum_period(
    sample_ohlcv,
):
    with pytest.raises(
        ValueError
    ):
        momentum(
            sample_ohlcv,
            period=0,
        )


def test_rsi_output_range(
    sample_ohlcv,
):
    rsi = (
        relative_strength_index(
            sample_ohlcv,
        )
    )

    latest = rsi.iloc[-1]

    assert (
        0 <= latest <= 100
    )


def test_invalid_rsi_period(
    sample_ohlcv,
):
    with pytest.raises(
        ValueError
    ):
        relative_strength_index(
            sample_ohlcv,
            period=0,
        )


def test_macd_shapes(
    sample_ohlcv,
):
    macd = (
        moving_average_convergence_divergence(
            sample_ohlcv
        )
    )

    assert (
        len(macd.macd)
        == len(
            sample_ohlcv
        )
    )

    assert (
        len(macd.signal)
        == len(
            sample_ohlcv
        )
    )

    assert (
        len(macd.histogram)
        == len(
            sample_ohlcv
        )
    )


def test_invalid_macd_periods(
    sample_ohlcv,
):
    with pytest.raises(
        ValueError
    ):
        (
            moving_average_convergence_divergence(
                sample_ohlcv,
                fast_period=30,
                slow_period=10,
            )
        )


def test_bollinger_bands(
    sample_ohlcv,
):
    bands = (
        bollinger_bands(
            sample_ohlcv
        )
    )

    assert (
        len(
            bands.upper_band
        )
        == len(
            sample_ohlcv
        )
    )

    assert (
        bands.upper_band.iloc[-1]
        >
        bands.lower_band.iloc[-1]
    )


def test_invalid_bollinger_window(
    sample_ohlcv,
):
    with pytest.raises(
        ValueError
    ):
        bollinger_bands(
            sample_ohlcv,
            window=0,
        )


def test_average_true_range(
    sample_ohlcv,
):
    atr = average_true_range(
        sample_ohlcv
    )

    assert (
        atr.iloc[-1]
        > 0
    )


def test_invalid_atr_period(
    sample_ohlcv,
):
    with pytest.raises(
        ValueError
    ):
        average_true_range(
            sample_ohlcv,
            period=0,
        )


def test_price_above_ma():

    assert (
        price_above_moving_average(
            120,
            100,
        )
        is True
    )


def test_price_below_ma():

    assert (
        price_below_moving_average(
            90,
            100,
        )
        is True
    )


def test_golden_cross():

    short = pd.Series(
        [1, 2, 4]
    )

    long = pd.Series(
        [2, 2, 3]
    )

    result = golden_cross(
        short,
        long,
    )

    assert (
        bool(result.iloc[-1])
        is True
    )


def test_death_cross():

    short = pd.Series(
        [4, 2, 1]
    )

    long = pd.Series(
        [2, 2, 2]
    )

    result = death_cross(
        short,
        long,
    )

    assert (
        bool(result.iloc[-1])
        is True
    )


def test_macd_bullish_crossover():

    macd = pd.Series(
        [-1.0, -0.5, 0.2]
    )

    signal = pd.Series(
        [-0.8, -0.3, 0.0]
    )

    result = (
        macd_bullish_crossover(
            type(
                "MACD",
                (),
                {
                    "macd": macd,
                    "signal": signal,
                },
            )
        )
    )

    assert (
        bool(result.iloc[-1])
        is True
    )


def test_macd_bearish_crossover():

    macd = pd.Series(
        [0.5, 0.2, -0.3]
    )

    signal = pd.Series(
        [0.2, 0.1, -0.1]
    )

    result = (
        macd_bearish_crossover(
            type(
                "MACD",
                (),
                {
                    "macd": macd,
                    "signal": signal,
                },
            )
        )
    )

    assert (
        bool(result.iloc[-1])
        is True
    )


def test_is_overbought():

    rsi = pd.Series(
        [50, 72]
    )

    result = (
        is_overbought(
            rsi
        )
    )

    assert (
        bool(result.iloc[-1])
        is True
    )


def test_is_oversold():

    rsi = pd.Series(
        [50, 25]
    )

    result = (
        is_oversold(
            rsi
        )
    )

    assert (
        bool(result.iloc[-1])
        is True
    )


def test_rsi_buy_signal():

    signal = rsi_signal(
        20,
    )

    assert (
        signal
        ==
        TradingSignal.BUY
    )


def test_rsi_sell_signal():

    signal = rsi_signal(
        80,
    )

    assert (
        signal
        ==
        TradingSignal.SELL
    )


def test_rsi_hold_signal():

    signal = rsi_signal(
        50,
    )

    assert (
        signal
        ==
        TradingSignal.HOLD
    )


def test_momentum_buy_signal():

    signal = (
        momentum_signal(
            5,
        )
    )

    assert (
        signal
        ==
        TradingSignal.BUY
    )


def test_momentum_sell_signal():

    signal = (
        momentum_signal(
            -2,
        )
    )

    assert (
        signal
        ==
        TradingSignal.SELL
    )


def test_momentum_hold_signal():

    signal = (
        momentum_signal(
            0,
        )
    )

    assert (
        signal
        ==
        TradingSignal.HOLD
    )


def test_bollinger_buy_signal():

    signal = (
        bollinger_band_signal(
            price=90,
            upper_band=120,
            lower_band=95,
        )
    )

    assert (
        signal
        ==
        TradingSignal.BUY
    )


def test_bollinger_sell_signal():

    signal = (
        bollinger_band_signal(
            price=130,
            upper_band=120,
            lower_band=95,
        )
    )

    assert (
        signal
        ==
        TradingSignal.SELL
    )


def test_bollinger_hold_signal():

    signal = (
        bollinger_band_signal(
            price=110,
            upper_band=120,
            lower_band=95,
        )
    )

    assert (
        signal
        ==
        TradingSignal.HOLD
    )


def test_vote_aggregation_buy():

    votes = [
        TradingSignal.BUY,
        TradingSignal.BUY,
        TradingSignal.HOLD,
    ]

    result = (
        aggregate_indicator_votes(
            votes
        )
    )

    assert (
        result
        ==
        TradingSignal.BUY
    )


def test_vote_aggregation_sell():

    votes = [
        TradingSignal.SELL,
        TradingSignal.SELL,
        TradingSignal.BUY,
    ]

    result = (
        aggregate_indicator_votes(
            votes
        )
    )

    assert (
        result
        ==
        TradingSignal.SELL
    )


def test_vote_aggregation_hold():

    votes = [
        TradingSignal.BUY,
        TradingSignal.SELL,
        TradingSignal.HOLD,
    ]

    result = (
        aggregate_indicator_votes(
            votes
        )
    )

    assert (
        result
        ==
        TradingSignal.HOLD
    )


def test_indicator_confidence():

    votes = [
        TradingSignal.BUY,
        TradingSignal.BUY,
        TradingSignal.HOLD,
        TradingSignal.BUY,
    ]

    confidence = (
        indicator_confidence(
            votes
        )
    )

    assert confidence == 0.75


def test_empty_confidence():

    confidence = (
        indicator_confidence(
            []
        )
    )

    assert confidence == 0.0


def test_technical_signal_summary():

    votes = [
        TradingSignal.BUY,
        TradingSignal.BUY,
        TradingSignal.HOLD,
        TradingSignal.SELL,
    ]

    summary = (
        technical_signal_summary(
            votes
        )
    )

    assert (
        summary["signal"]
        ==
        TradingSignal.BUY
    )

    assert (
        summary["confidence"]
        == 0.5
    )

    assert (
        summary["buy_votes"]
        == 2
    )


def test_compute_snapshot(
    sample_ohlcv,
):

    snapshot = (
        compute_technical_snapshot(
            sample_ohlcv
        )
    )

    required_keys = {
        "price",
        "sma_20",
        "ema_20",
        "rsi",
        "momentum",
        "macd",
        "macd_signal",
        "bb_upper",
        "bb_lower",
        "atr",
    }

    assert (
        required_keys
        <= snapshot.keys()
    )


def test_generate_indicator_votes(
    sample_ohlcv,
):

    snapshot = (
        compute_technical_snapshot(
            sample_ohlcv
        )
    )

    votes = (
        generate_indicator_votes(
            snapshot
        )
    )

    assert len(votes) == 4

    assert all(
        isinstance(
            vote,
            TradingSignal,
        )
        for vote in votes
    )
