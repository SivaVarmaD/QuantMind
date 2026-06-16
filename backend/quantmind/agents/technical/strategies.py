from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from quantmind.agents.technical.indicators import (
    compute_technical_snapshot,
    generate_indicator_votes,
    indicator_confidence,
)
from quantmind.agents.technical.patterns import (
    CandlestickPattern,
    detect_latest_pattern,
)
from quantmind.domain.enums import TradingSignal


@dataclass(slots=True)
class StrategyResult:
    """
    Output produced by a strategy.
    """

    signal: TradingSignal
    confidence: float
    explanation: str


def pattern_signal(
    pattern: CandlestickPattern,
) -> TradingSignal:
    """
    Convert candlestick patterns
    into directional signals.
    """

    bullish_patterns = {
        CandlestickPattern.HAMMER,
        CandlestickPattern.BULLISH_ENGULFING,
    }

    bearish_patterns = {
        CandlestickPattern.SHOOTING_STAR,
        CandlestickPattern.BEARISH_ENGULFING,
    }

    if pattern in bullish_patterns:
        return TradingSignal.BUY

    if pattern in bearish_patterns:
        return TradingSignal.SELL

    return TradingSignal.HOLD


def generate_strategy_result(
    data: pd.DataFrame,
) -> StrategyResult:
    """
    Generate explainable technical
    recommendations from indicators
    and candlestick patterns.
    """

    snapshot = (
        compute_technical_snapshot(
            data,
        )
    )

    indicator_votes = (
        generate_indicator_votes(
            snapshot,
        )
    )

    pattern = (
        detect_latest_pattern(
            data,
        )
    )

    pattern_vote = (
        pattern_signal(
            pattern,
        )
    )

    votes = [
        *indicator_votes,
        pattern_vote,
    ]

    buy_votes = votes.count(
        TradingSignal.BUY,
    )

    sell_votes = votes.count(
        TradingSignal.SELL,
    )

    if buy_votes > sell_votes:
        signal = (
            TradingSignal.BUY
        )

    elif sell_votes > buy_votes:
        signal = (
            TradingSignal.SELL
        )

    else:
        signal = (
            TradingSignal.HOLD
        )

    confidence = (
        indicator_confidence(
            votes,
        )
    )

    explanation = (
        f"Technical analysis generated "
        f"{signal.value} with "
        f"{confidence:.2f} confidence. "
        f"Pattern detected: "
        f"{pattern.value}. "
        f"Buy votes={buy_votes}, "
        f"Sell votes={sell_votes}."
    )

    return StrategyResult(
        signal=signal,
        confidence=confidence,
        explanation=explanation,
    )


def run_strategy_backtest(
    data: pd.DataFrame,
    minimum_history: int = 50,
) -> pd.DataFrame:
    """
    Run walk-forward strategy
    simulations.

    Returns a dataframe containing
    timestamped signals.
    """

    if len(data) < minimum_history:
        raise ValueError(
            "Insufficient data for "
            "backtesting."
        )

    results = []

    for index in range(
        minimum_history,
        len(data),
    ):

        history = (
            data.iloc[
                : index + 1
            ]
            .copy()
        )

        result = (
            generate_strategy_result(
                history,
            )
        )

        results.append(
            {
                "index": index,
                "timestamp": (
                    history.index[-1]
                    if isinstance(
                        history.index,
                        pd.DatetimeIndex,
                    )
                    else index
                ),
                "close": (
                    history[
                        "close"
                    ].iloc[-1]
                ),
                "signal": (
                    result.signal.value
                ),
                "confidence": (
                    result.confidence
                ),
            }
        )

    return pd.DataFrame(
        results,
    )


def signal_to_position(
    signal: TradingSignal,
) -> int:
    """
    Convert recommendations into
    position states.
    """

    mapping = {
        TradingSignal.BUY: 1,
        TradingSignal.SELL: -1,
        TradingSignal.HOLD: 0,
    }

    return mapping[
        signal
    ]


def calculate_strategy_returns(
    backtest_results: pd.DataFrame,
) -> pd.DataFrame:
    """
    Estimate strategy returns
    based on generated signals.
    """

    if backtest_results.empty:
        raise ValueError(
            "Backtest results "
            "cannot be empty."
        )

    results = (
        backtest_results
        .copy()
    )

    results[
        "asset_return"
    ] = (
        results["close"]
        .pct_change()
    )

    results[
        "position"
    ] = results[
        "signal"
    ].map(
        {
            "BUY": 1,
            "SELL": -1,
            "HOLD": 0,
        }
    )

    results[
        "strategy_return"
    ] = (
        results[
            "position"
        ]
        .shift(1)
        * results[
            "asset_return"
        ]
    )

    results[
        "cumulative_return"
    ] = (
        1
        + results[
            "strategy_return"
        ].fillna(0)
    ).cumprod()

    return results
