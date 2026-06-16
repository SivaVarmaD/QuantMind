from datetime import datetime

from quantmind.orchestrator.schemas import (
    AgentExecutionRecord,
    AgentRegistration,
    ExecutionTrace,
    WorkflowContext,
)


def test_execution_record():

    record = (
        AgentExecutionRecord(
            agent_name=(
                "technical"
            ),
            started_at=(
                datetime.utcnow()
            ),
        )
    )

    assert (
        record.status
        == "PENDING"
    )

    assert (
        record.attempts
        == 0
    )


def test_execution_trace():

    trace = (
        ExecutionTrace(
            workflow_id=(
                "wf_001"
            ),
            created_at=(
                datetime.utcnow()
            ),
        )
    )

    assert (
        len(
            trace.records
        )
        == 0
    )


def test_registration():

    registration = (
        AgentRegistration(
            name="technical",
        )
    )

    assert (
        registration.enabled
        is True
    )


def test_workflow_context():

    context = (
        WorkflowContext(
            request_id=(
                "req_001"
            ),
            symbol="AAPL",
        )
    )

    assert (
        context.symbol
        == "AAPL"
    )
