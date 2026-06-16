from quantmind.orchestrator.schemas import (
    WorkflowContext,
)

from quantmind.orchestrator.state import (
    OrchestratorState,
)


def create_state():

    return OrchestratorState(
        WorkflowContext(
            request_id="req_001",
            symbol="AAPL",
        )
    )


def test_start_agent():

    state = create_state()

    record = state.start_agent(
        "technical",
    )

    assert (
        record.status
        == "RUNNING"
    )

    assert (
        record.agent_name
        == "technical"
    )


def test_complete_agent():

    state = create_state()

    state.start_agent(
        "technical",
    )

    state.complete_agent(
        "technical",
        {
            "signal": "BUY",
        },
    )

    output = state.output(
        "technical",
    )

    assert (
        output["signal"]
        == "BUY"
    )


def test_fail_agent():

    state = create_state()

    state.start_agent(
        "technical",
    )

    state.fail_agent(
        "technical",
        "timeout",
    )

    trace = (
        state.execution_trace()
    )

    assert (
        trace.records[0]
        .status
        == "FAILED"
    )


def test_retry_agent():

    state = create_state()

    state.start_agent(
        "technical",
    )

    state.fail_agent(
        "technical",
        "error",
    )

    retry = state.retry_agent(
        "technical",
    )

    assert (
        retry.attempts
        == 2
    )


def test_context_updates():

    state = create_state()

    state.update_context(
        "market",
        "bullish",
    )

    assert (
        state.context_value(
            "market",
        )
        == "bullish"
    )


def test_summary():

    state = create_state()

    state.start_agent(
        "technical",
    )

    state.complete_agent(
        "technical",
        {},
    )

    summary = (
        state.workflow_summary()
    )

    assert (
        summary["completed"]
        == 1
    )
