from __future__ import annotations

from pydantic import BaseModel
from pydantic import Field

from quantmind.domain.enums import TradingSignal


class IndicatorValue(BaseModel):
    """
    Generic indicator representation.
    """

    name: str = Field(
        description="Indicator name.",
    )

    value: float = Field(
        description="Current indicator value.",
    )


class TechnicalSnapshot(BaseModel):
    """
    Latest computed technical metrics.
    """

    price: float

    sma_20: float

    ema_20: float

    rsi: float

    momentum: float

    macd: float

    macd_signal: float

    bb_upper: float

    bb_lower: float

    atr: float


class IndicatorVote(BaseModel):
    """
    Individual indicator recommendation.
    """

    indicator: str

    signal: TradingSignal

    explanation: str


class TechnicalRecommendation(BaseModel):
    """
    Final output produced by the
    Technical Analysis Agent.
    """

    signal: TradingSignal

    confidence: float = Field(
        ge=0.0,
        le=1.0,
    )

    explanation: str

    votes: list[IndicatorVote]

    snapshot: TechnicalSnapshot


class SupportResistanceLevel(BaseModel):
    """
    Support or resistance price level.
    """

    price: float

    strength: int = Field(
        ge=1,
    )

    touches: int = Field(
        ge=1,
    )


class SupportResistanceOutput(BaseModel):
    """
    Container for support and resistance
    detection results.
    """

    supports: list[
        SupportResistanceLevel
    ]

    resistances: list[
        SupportResistanceLevel
    ]
