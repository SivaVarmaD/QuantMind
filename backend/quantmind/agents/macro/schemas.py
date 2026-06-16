from __future__ import annotations

from pydantic import BaseModel
from pydantic import Field

from quantmind.domain.enums import (
    Outlook,
)


class MacroSnapshot(BaseModel):
    """
    Current macroeconomic indicators.
    """

    interest_rate: float

    inflation_rate: float

    gdp_growth: float

    unemployment_rate: float

    commodity_change_pct: float

    currency_strength_index: float


class MacroMetric(BaseModel):
    """
    Individual macro indicator evaluation.
    """

    name: str

    value: float

    outlook: Outlook

    explanation: str


class MacroRecommendation(BaseModel):
    """
    Final macroeconomic assessment.
    """

    outlook: Outlook

    confidence: float = Field(
        ge=0.0,
        le=1.0,
    )

    explanation: str

    metrics: list[
        MacroMetric
    ]
