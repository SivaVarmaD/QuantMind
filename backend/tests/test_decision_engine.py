import numpy as np

from quantmind.decision_engine.engine import (
    DecisionEngine,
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


def create_decision_inputs():

    return DecisionInputs(
        technical=TechnicalOutput(
            signal=TradingSignal.BUY,
            confidence=0.80,
            explanation=(
                "Strong bullish momentum."
            ),
        ),
        sentiment=SentimentOutput(
            sentiment=(
                SentimentLabel.POSITIVE
            ),
            confidence=0.75,
            explanation=(
                "Positive market sentiment."
            ),
        ),
        fundamental=FundamentalOutput(
            score=82,
            explanation=(
                "Strong fundamentals."
            ),
        ),
        macro=MacroOutput(
            outlook=Outlook.BULLISH,
            confidence=0.65,
            explanation=(
                "Supportive macro environment."
            ),
        ),
        risk=RiskOutput(
            risk_level=RiskLevel.LOW,
            allocation_suggestion=0.10,
            explanation=(
                "Portfolio risk acceptable."
            ),
        ),
    )


def test_decision_recommendation():

    engine = DecisionEngine()

    inputs = create_decision_inputs()

    result = engine.recommend(
        inputs,
    )

    assert (
        result.recommendation
        in TradingSignal
    )

    assert (
        0.0
        <= result.confidence
        <= 1.0
    )

    assert (
        len(
            result.rationale
        )
        > 0
    )


def test_component_scores():

    engine = DecisionEngine()

    inputs = create_decision_inputs()

    result = engine.recommend(
        inputs,
    )

    expected_keys = {
        "technical",
        "sentiment",
        "fundamental",
        "macro",
        "risk_factor",
    }

    assert (
        set(
            result.component_scores.keys()
        )
        == expected_keys
    )


def test_feature_vector_shape():

    engine = DecisionEngine()

    inputs = create_decision_inputs()

    vector = (
        engine.build_feature_vector(
            inputs,
        )
    )

    assert (
        vector.shape
        == (1, 8)
    )


def test_ensemble_score():

    engine = DecisionEngine()

    inputs = create_decision_inputs()

    score = (
        engine.ensemble_score(
            inputs,
        )
    )

    assert isinstance(
        score,
        float,
    )

    assert (
        -1.0
        <= score
        <= 1.0
    )


def test_health_check():

    engine = DecisionEngine()

    health = (
        engine.health_check()
    )

    assert (
        health["engine"]
        == "decision_engine"
    )

    assert (
        health["ensemble"]
        == "healthy"
    )


def test_meta_learning_training():

    engine = DecisionEngine(
        use_meta_learning=True,
    )

    features = np.random.rand(
        100,
        8,
    )

    labels = np.random.randint(
        0,
        3,
        100,
    )

    metrics = (
        engine.train_meta_classifier(
            features,
            labels,
        )
    )

    assert (
        "accuracy"
        in metrics
    )

    assert (
        engine.meta_classifier
        .is_trained
        is True
    )


def test_meta_learning_prediction():

    engine = DecisionEngine(
        use_meta_learning=True,
    )

    features = np.random.rand(
        120,
        8,
    )

    labels = np.random.randint(
        0,
        3,
        120,
    )

    engine.train_meta_classifier(
        features,
        labels,
    )

    inputs = create_decision_inputs()

    result = engine.recommend(
        inputs,
    )

    assert (
        result.recommendation
        in TradingSignal
    )


def test_recommendation_result_fields():

    engine = DecisionEngine()

    inputs = create_decision_inputs()

    result = engine.recommend(
        inputs,
    )

    assert hasattr(
        result,
        "recommendation",
    )

    assert hasattr(
        result,
        "confidence",
    )

    assert hasattr(
        result,
        "rationale",
    )

    assert hasattr(
        result,
        "component_scores",
    )
