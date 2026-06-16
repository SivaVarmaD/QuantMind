from __future__ import annotations

from pydantic import BaseModel
from pydantic import Field

from quantmind.domain.enums import (
    RiskLevel,
)


class RiskInput(BaseModel):
    """
    Input required for risk analysis.
    """

    portfolio_value: float = Field(
        gt=0,
    )

    available_cash: float = Field(
        ge=0,
    )

    asset_price: float = Field(
        gt=0,
    )

    annualized_volatility: float = Field(
        ge=0,
    )

    max_portfolio_risk_pct: float = Field(
        default=0.02,
        gt=0,
        le=1,
    )

    stop_loss_pct: float = Field(
        default=0.05,
        gt=0,
        le=1,
    )

    current_exposure_pct: float = Field(
        default=0.0,
        ge=0,
        le=1,
    )


class PositionSizingResult(BaseModel):

    recommended_shares: int

    capital_required: float

    risk_per_share: float


class VaRResult(BaseModel):

    value_at_risk: float

    confidence_level: float

    holding_period_days: int


class DiversificationResult(BaseModel):

    diversification_score: float

    explanation: str


class RiskRecommendation(BaseModel):

    risk_level: RiskLevel

    allocation_suggestion: float

    explanation: str

    position_size: PositionSizingResult

    var: VaRResult
