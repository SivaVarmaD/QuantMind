from __future__ import annotations

from collections import Counter

from quantmind.agents.macro.indicators import (
    commodity_outlook,
    currency_outlook,
    gdp_outlook,
    inflation_outlook,
    interest_rate_outlook,
    unemployment_outlook,
)

from quantmind.agents.macro.schemas import (
    MacroMetric,
    MacroRecommendation,
    MacroSnapshot,
)

from quantmind.domain.agent_outputs import (
    MacroOutput,
)

from quantmind.domain.enums import (
    Outlook,
)


class MacroeconomicAnalysisAgent:
    """
    Evaluates macroeconomic conditions
    and produces an explainable market
    outlook.
    """

    name = "macroeconomic_analysis"

    def analyze(
        self,
        snapshot: MacroSnapshot,
    ) -> MacroRecommendation:
        """
        Analyze macroeconomic indicators.

        Args:
            snapshot:
                Current macroeconomic state.

        Returns:
            MacroRecommendation.
        """

        metrics = [
            MacroMetric(
                name="Interest Rate",
                value=snapshot.interest_rate,
                outlook=interest_rate_outlook(
                    snapshot.interest_rate,
                ),
                explanation=(
                    f"Interest rate at "
                    f"{snapshot.interest_rate:.2f}%."
                ),
            ),
            MacroMetric(
                name="Inflation",
                value=snapshot.inflation_rate,
                outlook=inflation_outlook(
                    snapshot.inflation_rate,
                ),
                explanation=(
                    f"Inflation rate at "
                    f"{snapshot.inflation_rate:.2f}%."
                ),
            ),
            MacroMetric(
                name="GDP Growth",
                value=snapshot.gdp_growth,
                outlook=gdp_outlook(
                    snapshot.gdp_growth,
                ),
                explanation=(
                    f"GDP growth at "
                    f"{snapshot.gdp_growth:.2f}%."
                ),
            ),
            MacroMetric(
                name="Unemployment",
                value=snapshot.unemployment_rate,
                outlook=unemployment_outlook(
                    snapshot.unemployment_rate,
                ),
                explanation=(
                    f"Unemployment rate at "
                    f"{snapshot.unemployment_rate:.2f}%."
                ),
            ),
            MacroMetric(
                name="Commodity Trend",
                value=snapshot.commodity_change_pct,
                outlook=commodity_outlook(
                    snapshot.commodity_change_pct,
                ),
                explanation=(
                    f"Commodity prices changed "
                    f"{snapshot.commodity_change_pct:.2f}%."
                ),
            ),
            MacroMetric(
                name="Currency Strength",
                value=snapshot.currency_strength_index,
                outlook=currency_outlook(
                    snapshot.currency_strength_index,
                ),
                explanation=(
                    f"Currency strength index at "
                    f"{snapshot.currency_strength_index:.2f}."
                ),
            ),
        ]

        outlooks = [
            metric.outlook
            for metric in metrics
        ]

        counts = Counter(
            outlooks,
        )

        bullish = counts[
            Outlook.BULLISH
        ]

        bearish = counts[
            Outlook.BEARISH
        ]

        neutral = counts[
            Outlook.NEUTRAL
        ]

        if bullish > bearish:
            final_outlook = (
                Outlook.BULLISH
            )
        elif bearish > bullish:
            final_outlook = (
                Outlook.BEARISH
            )
        else:
            final_outlook = (
                Outlook.NEUTRAL
            )

        confidence = round(
            counts[
                final_outlook
            ]
            / len(metrics),
            2,
        )

        explanation = (
            f"Macro outlook: "
            f"{final_outlook.value}. "
            f"Bullish indicators={bullish}, "
            f"Bearish indicators={bearish}, "
            f"Neutral indicators={neutral}."
        )

        return MacroRecommendation(
            outlook=final_outlook,
            confidence=confidence,
            explanation=explanation,
            metrics=metrics,
        )

    def generate_output(
        self,
        snapshot: MacroSnapshot,
    ) -> MacroOutput:
        """
        Produce orchestrator-compatible
        output.
        """

        recommendation = (
            self.analyze(
                snapshot,
            )
        )

        return MacroOutput(
            outlook=(
                recommendation.outlook
            ),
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
        Health check endpoint.
        """

        return {
            "agent": self.name,
            "status": "healthy",
        }
