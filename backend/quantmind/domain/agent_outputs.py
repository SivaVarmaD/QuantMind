from pydantic import BaseModel

from quantmind.domain.enums import (
    Outlook,
    RiskLevel,
    SentimentLabel,
    TradingSignal,
)


class TechnicalOutput(BaseModel):

    signal: TradingSignal

    confidence: float

    explanation: str


class SentimentOutput(BaseModel):

    sentiment: SentimentLabel

    confidence: float

    explanation: str


class FundamentalOutput(BaseModel):

    score: int

    explanation: str


class MacroOutput(BaseModel):

    outlook: Outlook

    confidence: float

    explanation: str


class RiskOutput(BaseModel):

    risk_level: RiskLevel

    allocation_suggestion: float

    explanation: str
