from __future__ import annotations

from quantmind.decision_engine.schemas import (
    AgentWeights,
    DecisionInputs,
)

from quantmind.decision_engine.weighting import (
    aggregate_score,
    confidence_from_score,
    score_to_signal,
    weighted_component_scores,
)

from quantmind.domain.enums import (
    TradingSignal,
)


class WeightedEnsemble:
    """
    Weighted ensemble implementation for
    aggregating agent outputs into an
    explainable recommendation.

    The ensemble itself is deterministic
    and does not use LLM prompting.
    """

    def __init__(
        self,
        weights: AgentWeights | None = None,
    ):

        self.weights = (
            weights
            if weights is not None
            else AgentWeights()
        )

    def predict(
        self,
        inputs: DecisionInputs,
    ) -> tuple[
        TradingSignal,
        float,
        dict[str, float],
    ]:
        """
        Generate a recommendation.

        Returns:
            (
                signal,
                confidence,
                component_scores,
            )
        """

        component_scores = (
            weighted_component_scores(
                inputs=inputs,
                weights=self.weights,
            )
        )

        ensemble_score = (
            aggregate_score(
                component_scores,
            )
        )

        signal = (
            score_to_signal(
                ensemble_score,
            )
        )

        confidence = (
            confidence_from_score(
                ensemble_score,
            )
        )

        return (
            signal,
            confidence,
            component_scores,
        )

    def rationale(
        self,
        inputs: DecisionInputs,
        component_scores: dict[
            str,
            float,
        ],
        signal: TradingSignal,
    ) -> str:
        """
        Generate an explainable
        rationale for the decision.
        """

        strongest_driver = max(
            (
                "technical",
                "sentiment",
                "fundamental",
                "macro",
            ),
            key=lambda key: abs(
                component_scores[
                    key
                ]
            ),
        )

        return (
            f"Recommendation "
            f"{signal.value} generated "
            f"using weighted ensemble "
            f"aggregation. "
            f"Technical="
            f"{component_scores['technical']:.2f}, "
            f"Sentiment="
            f"{component_scores['sentiment']:.2f}, "
            f"Fundamental="
            f"{component_scores['fundamental']:.2f}, "
            f"Macro="
            f"{component_scores['macro']:.2f}. "
            f"Primary driver: "
            f"{strongest_driver}. "
            f"Risk adjustment factor="
            f"{component_scores['risk_factor']:.2f}."
        )
