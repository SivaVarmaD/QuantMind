from __future__ import annotations

import re

from quantmind.domain.enums import (
    SentimentLabel,
)


POSITIVE_WORDS = {
    "growth",
    "beat",
    "profit",
    "bullish",
    "strong",
    "upgrade",
    "outperform",
    "positive",
    "optimistic",
    "record",
}

NEGATIVE_WORDS = {
    "loss",
    "miss",
    "decline",
    "bearish",
    "downgrade",
    "weak",
    "negative",
    "risk",
    "lawsuit",
    "recession",
}


def preprocess_text(
    text: str,
) -> list[str]:
    """
    Normalize text into tokens.
    """

    text = text.lower()

    text = re.sub(
        r"[^a-zA-Z\s]",
        " ",
        text,
    )

    return text.split()


def lexicon_sentiment(
    text: str,
) -> tuple[
    SentimentLabel,
    float,
]:
    """
    Lightweight fallback sentiment
    scorer used when transformer
    models are unavailable.
    """

    tokens = preprocess_text(
        text,
    )

    positive = sum(
        token in POSITIVE_WORDS
        for token in tokens
    )

    negative = sum(
        token in NEGATIVE_WORDS
        for token in tokens
    )

    total = (
        positive + negative
    )

    if total == 0:

        return (
            SentimentLabel.NEUTRAL,
            0.50,
        )

    confidence = round(
        max(
            positive,
            negative,
        )
        / total,
        2,
    )

    if positive > negative:

        return (
            SentimentLabel.POSITIVE,
            confidence,
        )

    if negative > positive:

        return (
            SentimentLabel.NEGATIVE,
            confidence,
        )

    return (
        SentimentLabel.NEUTRAL,
        0.50,
    )
