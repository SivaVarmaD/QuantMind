from __future__ import annotations

from pydantic import BaseModel
from pydantic import Field

from quantmind.domain.enums import (
    SentimentLabel,
)


class SentimentDocument(BaseModel):
    """
    Individual text document analyzed
    by the sentiment agent.
    """

    source: str

    content: str

    relevance_score: float = Field(
        default=1.0,
        ge=0.0,
        le=1.0,
    )


class SentimentDriver(BaseModel):
    """
    Key factor influencing the
    overall sentiment score.
    """

    topic: str

    sentiment: SentimentLabel

    explanation: str


class SentimentRecommendation(BaseModel):
    """
    Explainable sentiment output.
    """

    sentiment: SentimentLabel

    confidence: float = Field(
        ge=0.0,
        le=1.0,
    )

    explanation: str

    drivers: list[
        SentimentDriver
    ]


class DocumentSentiment(BaseModel):
    """
    Sentiment classification for
    an individual document.
    """

    source: str

    sentiment: SentimentLabel

    confidence: float = Field(
        ge=0.0,
        le=1.0,
    )
