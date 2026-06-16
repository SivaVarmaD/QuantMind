from quantmind.decision_engine.ensemble import (
    WeightedEnsemble,
)

from quantmind.decision_engine.schemas import (
    DecisionInputs,
)

from quantmind.domain.agent_outputs import (
    FundamentalOutput,
    MacroOutput,
    RiskOutput,
    SentimentOutput,
    TechnicalOutput,
)

from quantmind.domain.enums import (
    Outlook,
    RiskLevel,
    SentimentLabel,
    TradingSignal,
)


def create_inputs():

    return DecisionInputs(
        technical=TechnicalOutput(
            signal=TradingSignal.BUY,
            confidence=0.8,
            explanation="Bullish momentum.",
        ),
        sentiment=SentimentOutput(
            sentiment=(
                SentimentLabel.POSITIVE
            ),
            confidence=0.7,
            explanation=(
                "Positive sentiment."
            ),
        ),
        fundamental=FundamentalOutput(
            score=80,
            explanation=(
                "Strong fundamentals."
            ),
        ),
        macro=MacroOutput(
            outlook=(
                Outlook.BULLISH
            ),
            confidence=0.6,
            explanation=(
                "Favorable macro."
            ),
        ),
        risk=RiskOutput(
            risk_level=(
                RiskLevel.LOW
            ),
            allocation_suggestion=0.10,
            explanation=(
                "Low portfolio risk."
            ),
        ),
    )


def test_predict():

    ensemble = (
        WeightedEnsemble()
    )

    signal, confidence, scores = (
        ensemble.predict(
            create_inputs(),
        )
    )

    assert (
        signal
        ==
        TradingSignal.BUY
    )

    assert (
        0.0
        <= confidence
        <= 1.0
    )

    assert (
        len(scores)
        == 5
    )


def test_rationale():

    ensemble = (
        WeightedEnsemble()
    )

    signal, _, scores = (
        ensemble.predict(
            create_inputs(),
        )
    )

    rationale = (
        ensemble.rationale(
            inputs=(
                create_inputs()
            ),
            component_scores=(
                scores
            ),
            signal=signal,
        )
    )

    assert (
        signal.value
        in rationale
    )

    assert (
        "Technical="
        in rationale
    )

    assert (
        "Primary driver:"
        in rationale
    )
