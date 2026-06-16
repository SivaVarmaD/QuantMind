from __future__ import annotations

from quantmind.decision_engine.schemas import (
    AgentWeights,
    DecisionInputs,
)

from quantmind.domain.enums import (
    Outlook,
    RiskLevel,
    SentimentLabel,
    TradingSignal,
)


def signal_to_numeric(
    signal: TradingSignal,
) -> float:
    """
    Convert trading signals into
    numeric values.

    BUY  -> +1
    HOLD ->  0
    SELL -> -1
    """

    mapping = {
        TradingSignal.BUY: 1.0,
        TradingSignal.HOLD: 0.0,
        TradingSignal.SELL: -1.0,
    }

    return mapping[
        signal
    ]


def sentiment_to_numeric(
    sentiment: SentimentLabel,
) -> float:
    """
    Convert sentiment labels into
    numeric values.
    """

    mapping = {
        SentimentLabel.POSITIVE: 1.0,
        SentimentLabel.NEUTRAL: 0.0,
        SentimentLabel.NEGATIVE: -1.0,
    }

    return mapping[
        sentiment
    ]


def outlook_to_numeric(
    outlook: Outlook,
) -> float:
    """
    Convert macro outlooks into
    numeric values.
    """

    mapping = {
        Outlook.BULLISH: 1.0,
        Outlook.NEUTRAL: 0.0,
        Outlook.BEARISH: -1.0,
    }

    return mapping[
        outlook
    ]


def fundamental_score_to_numeric(
    score: int,
) -> float:
    """
    Convert fundamental scores
    into [-1, 1].
    """

    normalized = (
        score - 50
    ) / 50

    return max(
        min(
            normalized,
            1.0,
        ),
        -1.0,
    )


def risk_adjustment_factor(
    risk_level: RiskLevel,
) -> float:
    """
    Reduce conviction based on
    portfolio risk.
    """

    mapping = {
        RiskLevel.LOW: 1.0,
        RiskLevel.MEDIUM: 0.75,
        RiskLevel.HIGH: 0.50,
    }

    return mapping[
        risk_level
    ]


def weighted_component_scores(
    inputs: DecisionInputs,
    weights: AgentWeights,
) -> dict[str, float]:
    """
    Compute weighted component
    contributions.
    """

    normalized_weights = (
        weights.normalized()
    )

    technical_score = (
        signal_to_numeric(
            inputs.technical.signal
        )
        * inputs.technical.confidence
        * normalized_weights[
            "technical"
        ]
    )

    sentiment_score = (
        sentiment_to_numeric(
            inputs.sentiment.sentiment
        )
        * inputs.sentiment.confidence
        * normalized_weights[
            "sentiment"
        ]
    )

    fundamental_score = (
        fundamental_score_to_numeric(
            inputs.fundamental.score
        )
        * normalized_weights[
            "fundamental"
        ]
    )

    macro_score = (
        outlook_to_numeric(
            inputs.macro.outlook
        )
        * inputs.macro.confidence
        * normalized_weights[
            "macro"
        ]
    )

    risk_factor = (
        risk_adjustment_factor(
            inputs.risk.risk_level
        )
    )

    return {
        "technical": round(
            technical_score,
            4,
        ),
        "sentiment": round(
            sentiment_score,
            4,
        ),
        "fundamental": round(
            fundamental_score,
            4,
        ),
        "macro": round(
            macro_score,
            4,
        ),
        "risk_factor": round(
            risk_factor,
            4,
        ),
    }


def aggregate_score(
    component_scores: dict[
        str,
        float,
    ],
) -> float:
    """
    Aggregate weighted component
    contributions into a final
    ensemble score.
    """

    total_score = (
        component_scores[
            "technical"
        ]
        + component_scores[
            "sentiment"
        ]
        + component_scores[
            "fundamental"
        ]
        + component_scores[
            "macro"
        ]
    )

    total_score *= (
        component_scores[
            "risk_factor"
        ]
    )

    return round(
        total_score,
        4,
    )


def score_to_signal(
    score: float,
    buy_threshold: float = 0.20,
    sell_threshold: float = -0.20,
) -> TradingSignal:
    """
    Convert aggregate ensemble
    scores into recommendations.
    """

    if score >= buy_threshold:

        return (
            TradingSignal.BUY
        )

    if score <= sell_threshold:

        return (
            TradingSignal.SELL
        )

    return (
        TradingSignal.HOLD
    )


def confidence_from_score(
    score: float,
) -> float:
    """
    Estimate recommendation
    confidence from the ensemble
    score magnitude.
    """

    confidence = min(
        abs(score),
        1.0,
    )

    return round(
        confidence,
        2,
    )
