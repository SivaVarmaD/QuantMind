from __future__ import annotations

from pydantic import BaseModel
from pydantic import Field

from quantmind.domain.agent_outputs import (
    FundamentalOutput,
    MacroOutput,
    RiskOutput,
    SentimentOutput,
    TechnicalOutput,
)

from quantmind.domain.enums import (
    TradingSignal,
)


class AgentWeights(BaseModel):
    """
    Configurable ensemble weights.
    """

    technical: float = Field(
        default=0.30,
        ge=0,
    )

    sentiment: float = Field(
        default=0.20,
        ge=0,
    )

    fundamental: float = Field(
        default=0.30,
        ge=0,
    )

    macro: float = Field(
        default=0.20,
        ge=0,
    )

    def normalized(
        self,
    ) -> dict[str, float]:

        values = {
            "technical": self.technical,
            "sentiment": self.sentiment,
            "fundamental": self.fundamental,
            "macro": self.macro,
        }

        total = sum(
            values.values()
        )

        if total <= 0:
            raise ValueError(
                "Total weight must "
                "be positive."
            )

        return {
            key: value / total
            for key, value
            in values.items()
        }


class DecisionInputs(BaseModel):
    """
    Outputs from all agents required
    by the Decision Engine.
    """

    technical: TechnicalOutput

    sentiment: SentimentOutput

    fundamental: FundamentalOutput

    macro: MacroOutput

    risk: RiskOutput


class RecommendationResult(BaseModel):
    """
    Final explainable recommendation.
    """

    recommendation: TradingSignal

    confidence: float = Field(
        ge=0.0,
        le=1.0,
    )

    rationale: str

    component_scores: dict[
        str,
        float,
    ]
