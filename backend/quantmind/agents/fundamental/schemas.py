from __future__ import annotations

from pydantic import BaseModel
from pydantic import Field


class FinancialSnapshot(BaseModel):
    """
    Standardized financial data used by the
    Fundamental Analysis Agent.
    """

    revenue_current: float

    revenue_previous: float

    net_income_current: float

    net_income_previous: float

    operating_income: float

    free_cash_flow: float

    total_debt: float

    shareholders_equity: float

    total_assets: float

    earnings_per_share: float

    share_price: float

    guidance_change_pct: float = 0.0


class FundamentalMetric(BaseModel):
    """
    Individual financial metric output.
    """

    name: str

    value: float

    score: int = Field(
        ge=0,
        le=100,
    )

    explanation: str


class FundamentalRecommendation(BaseModel):
    """
    Final recommendation produced by the
    Fundamental Analysis Agent.
    """

    score: int = Field(
        ge=0,
        le=100,
    )

    explanation: str

    metrics: list[
        FundamentalMetric
    ]
