from quantmind.observability.metrics import (
    ACTIVE_WORKFLOWS,
    AGENT_EXECUTIONS,
    MetricsCollector,
    RECOMMENDATIONS_GENERATED,
    REQUEST_COUNT,
)


def test_record_request():

    before = REQUEST_COUNT.labels(
        method="GET",
        endpoint="/health",
        status="200",
    )._value.get()

    MetricsCollector.record_request(
        method="GET",
        endpoint="/health",
        status=200,
    )

    after = REQUEST_COUNT.labels(
        method="GET",
        endpoint="/health",
        status="200",
    )._value.get()

    assert after == before + 1


def test_request_latency():

    with MetricsCollector.track_request_latency(
        method="GET",
        endpoint="/health",
    ):

        pass

    assert True


def test_agent_execution():

    before = AGENT_EXECUTIONS.labels(
        agent="technical",
        status="COMPLETED",
    )._value.get()

    MetricsCollector.record_agent_execution(
        agent="technical",
        status="COMPLETED",
    )

    after = AGENT_EXECUTIONS.labels(
        agent="technical",
        status="COMPLETED",
    )._value.get()

    assert after == before + 1


def test_recommendation_counter():

    before = RECOMMENDATIONS_GENERATED.labels(
        recommendation="BUY",
    )._value.get()

    MetricsCollector.record_recommendation(
        "BUY",
    )

    after = RECOMMENDATIONS_GENERATED.labels(
        recommendation="BUY",
    )._value.get()

    assert after == before + 1


def test_workflow_gauge():

    initial = ACTIVE_WORKFLOWS._value.get()

    MetricsCollector.increment_workflows()

    assert (
        ACTIVE_WORKFLOWS._value.get()
        == initial + 1
    )

    MetricsCollector.decrement_workflows()

    assert (
        ACTIVE_WORKFLOWS._value.get()
        == initial
    )


def test_export_metrics():

    output = MetricsCollector.export()

    assert isinstance(
        output,
        bytes,
    )

    assert (
        b"quantmind_api_requests_total"
        in output
    )
