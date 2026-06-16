from quantmind.decision_engine.schemas import (
    AgentWeights,
)


def test_weight_normalization():

    weights = AgentWeights(
        technical=3,
        sentiment=2,
        fundamental=3,
        macro=2,
    )

    normalized = (
        weights.normalized()
    )

    assert round(
        sum(
            normalized.values()
        ),
        5,
    ) == 1.0

    assert (
        normalized["technical"]
        == 0.3
    )
