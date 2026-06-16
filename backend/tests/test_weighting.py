from quantmind.decision_engine.weighting import (
    confidence_from_score,
    fundamental_score_to_numeric,
    risk_adjustment_factor,
    score_to_signal,
    signal_to_numeric,
)

from quantmind.domain.enums import (
    RiskLevel,
    TradingSignal,
)


def test_signal_conversion():

    assert (
        signal_to_numeric(
            TradingSignal.BUY
        )
        == 1.0
    )

    assert (
        signal_to_numeric(
            TradingSignal.HOLD
        )
        == 0.0
    )

    assert (
        signal_to_numeric(
            TradingSignal.SELL
        )
        == -1.0
    )


def test_fundamental_conversion():

    assert (
        fundamental_score_to_numeric(
            100
        )
        == 1.0
    )

    assert (
        fundamental_score_to_numeric(
            50
        )
        == 0.0
    )

    assert (
        fundamental_score_to_numeric(
            0
        )
        == -1.0
    )


def test_risk_factor():

    assert (
        risk_adjustment_factor(
            RiskLevel.LOW
        )
        == 1.0
    )

    assert (
        risk_adjustment_factor(
            RiskLevel.HIGH
        )
        == 0.5
    )


def test_score_to_signal():

    assert (
        score_to_signal(
            0.5
        )
        ==
        TradingSignal.BUY
    )

    assert (
        score_to_signal(
            -0.5
        )
        ==
        TradingSignal.SELL
    )

    assert (
        score_to_signal(
            0.0
        )
        ==
        TradingSignal.HOLD
    )


def test_confidence():

    assert (
        confidence_from_score(
            0.6
        )
        == 0.6
    )

    assert (
        confidence_from_score(
            2.0
        )
        == 1.0
    )
