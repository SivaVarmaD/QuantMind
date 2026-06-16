from quantmind.observability.health import (
    HealthAggregator,
)

from quantmind.observability.tracing import (
    Tracer,
)


def test_health_aggregator():

    aggregator = (
        HealthAggregator()
    )

    aggregator.register(
        "database",
        lambda: {
            "status":
            "healthy",
        },
    )

    aggregator.register(
        "redis",
        lambda: {
            "status":
            "healthy",
        },
    )

    result = (
        aggregator.run()
    )

    assert (
        result["status"]
        == "healthy"
    )

    assert (
        "database"
        in result[
            "components"
        ]
    )


def test_degraded_health():

    aggregator = (
        HealthAggregator()
    )

    aggregator.register(
        "database",
        lambda: {
            "status":
            "healthy",
        },
    )

    aggregator.register(
        "redis",
        lambda: {
            "status":
            "unhealthy",
        },
    )

    result = (
        aggregator.run()
    )

    assert (
        result["status"]
        == "degraded"
    )


def test_tracing():

    tracer = Tracer()

    with tracer.start_span(
        "technical_agent",
    ) as span:

        assert (
            span.name
            == "technical_agent"
        )

    spans = tracer.spans()

    assert (
        len(spans)
        == 1
    )

    assert (
        spans[0]
        .duration_seconds
        is not None
    )


def test_clear_spans():

    tracer = Tracer()

    with tracer.start_span(
        "workflow",
    ):

        pass

    tracer.clear()

    assert (
        len(
            tracer.spans()
        )
        == 0
    )
