from __future__ import annotations

import pandas as pd

from quantmind.agents.technical.indicators import (
    compute_technical_snapshot,
    generate_indicator_votes,
)
from quantmind.agents.technical.patterns import (
    detect_latest_pattern,
)
from quantmind.agents.technical.schemas import (
    IndicatorVote,
    TechnicalRecommendation,
    TechnicalSnapshot,
)
from quantmind.agents.technical.strategies import (
    generate_strategy_result,
    pattern_signal,
)
from quantmind.domain.enums import TradingSignal
from quantmind.domain.agent_outputs import (
    TechnicalOutput,
)


class TechnicalAnalysisAgent:
    """
    Technical analysis agent responsible for
    synthesizing indicator signals into an
    explainable recommendation.
    """

    name = "technical_analysis"

    def analyze(
        self,
        market_data: pd.DataFrame,
    ) -> TechnicalRecommendation:
        """
        Perform technical analysis on OHLCV data.

        Args:
            market_data:
                DataFrame containing OHLCV data.

        Returns:
            TechnicalRecommendation object.
        """

        strategy_result = generate_strategy_result(
            market_data,
        )

        snapshot_dict = compute_technical_snapshot(
            market_data,
        )

        snapshot = TechnicalSnapshot(
            **snapshot_dict,
        )

        indicator_signals = generate_indicator_votes(
            snapshot_dict,
        )

        pattern = detect_latest_pattern(
            market_data,
        )

        votes: list[IndicatorVote] = []

        indicator_names = [
            "RSI",
            "MACD",
            "Momentum",
            "Bollinger Bands",
        ]

        explanations = {
            TradingSignal.BUY: "Indicator suggests bullish conditions.",
            TradingSignal.SELL: "Indicator suggests bearish conditions.",
            TradingSignal.HOLD: "Indicator suggests neutral conditions.",
        }

        for name, signal in zip(
            indicator_names,
            indicator_signals,
        ):
            votes.append(
                IndicatorVote(
                    indicator=name,
                    signal=signal,
                    explanation=explanations[
                        signal
                    ],
                )
            )

        pattern_vote = pattern_signal(
            pattern,
        )

        votes.append(
            IndicatorVote(
                indicator="Candlestick Pattern",
                signal=pattern_vote,
                explanation=(
                    f"Detected pattern: "
                    f"{pattern.value}"
                ),
            )
        )

        return TechnicalRecommendation(
            signal=strategy_result.signal,
            confidence=(
                strategy_result.confidence
            ),
            explanation=(
                strategy_result.explanation
            ),
            votes=votes,
            snapshot=snapshot,
        )

    def generate_output(
        self,
        market_data: pd.DataFrame,
    ) -> TechnicalOutput:
        """
        Generate the standardized agent
        output used by the orchestrator.
        """

        recommendation = self.analyze(
            market_data,
        )

        return TechnicalOutput(
            signal=recommendation.signal,
            confidence=(
                recommendation.confidence
            ),
            explanation=(
                recommendation.explanation
            ),
        )

    def health_check(
        self,
    ) -> dict:
        """
        Simple health status endpoint
        for observability.
        """

        return {
            "agent": self.name,
            "status": "healthy",
        }
