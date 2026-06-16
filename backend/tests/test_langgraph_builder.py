from quantmind.orchestrator.langgraph_builder import (
    LangGraphOrchestrator,
)

from quantmind.orchestrator.registry import (
    AgentRegistry,
)

from quantmind.orchestrator.schemas import (
    WorkflowContext,
)

from quantmind.orchestrator.state import (
    OrchestratorState,
)


def test_workflow_execution():

    registry = AgentRegistry()

    execution_order = []

    def technical_agent(
        context,
    ):

        execution_order.append(
            "technical",
        )

        return {
            "signal": "BUY",
        }

    def sentiment_agent(
        context,
    ):

        execution_order.append(
            "sentiment",
        )

        return {
            "sentiment":
            "POSITIVE",
        }

    registry.register(
        name="technical",
        agent=technical_agent,
    )

    registry.register(
        name="sentiment",
        agent=sentiment_agent,
    )

    orchestrator = (
        LangGraphOrchestrator(
            registry=registry,
        )
    )

    state = OrchestratorState(
        WorkflowContext(
            request_id="req_001",
            symbol="AAPL",
        )
    )

    result = orchestrator.run(
        state,
        workflow=[
            "technical",
            "sentiment",
        ],
    )

    assert (
        execution_order
        ==
        [
            "technical",
            "sentiment",
        ]
    )

    assert (
        result.output(
            "technical",
        )["signal"]
        == "BUY"
    )

    assert (
        result.output(
            "sentiment",
        )["sentiment"]
        == "POSITIVE"
    )


def test_context_propagation():

    registry = AgentRegistry()

    def technical_agent(
        context,
    ):

        return {
            "signal": "BUY",
        }

    def sentiment_agent(
        context,
    ):

        technical = (
            context.payload.get(
                "technical",
            )
        )

        return {
            "received":
            technical[
                "signal"
            ],
        }

    registry.register(
        "technical",
        technical_agent,
    )

    registry.register(
        "sentiment",
        sentiment_agent,
    )

    orchestrator = (
        LangGraphOrchestrator(
            registry=registry,
        )
    )

    state = OrchestratorState(
        WorkflowContext(
            request_id="req_001",
            symbol="AAPL",
        )
    )

    result = orchestrator.run(
        state,
        workflow=[
            "technical",
            "sentiment",
        ],
    )

    assert (
        result.output(
            "sentiment",
        )["received"]
        == "BUY"
    )


def test_execution_trace():

    registry = AgentRegistry()

    registry.register(
        "technical",
        lambda context: {
            "signal": "BUY",
        },
    )

    orchestrator = (
        LangGraphOrchestrator(
            registry=registry,
        )
    )

    state = OrchestratorState(
        WorkflowContext(
            request_id="req_001",
            symbol="AAPL",
        )
    )

    result = orchestrator.run(
        state,
        workflow=[
            "technical",
        ],
    )

    trace = (
        result.execution_trace()
    )

    assert (
        len(
            trace.records,
        )
        == 1
    )

    assert (
        trace.records[
            0
        ].status
        == "COMPLETED"
    )


def test_agent_failure():

    registry = AgentRegistry()

    def failing_agent(
        context,
    ):

        raise RuntimeError(
            "agent failure",
        )

    registry.register(
        "technical",
        failing_agent,
    )

    orchestrator = (
        LangGraphOrchestrator(
            registry=registry,
        )
    )

    state = OrchestratorState(
        WorkflowContext(
            request_id="req_001",
            symbol="AAPL",
        )
    )

    try:

        orchestrator.run(
            state,
            workflow=[
                "technical",
            ],
        )

        assert False

    except RuntimeError:

        trace = (
            state.execution_trace()
        )

        assert (
            trace.records[
                0
            ].status
            == "FAILED"
        )


def test_health_check():

    registry = AgentRegistry()

    registry.register(
        "technical",
        lambda context: {},
    )

    orchestrator = (
        LangGraphOrchestrator(
            registry=registry,
        )
    )

    health = (
        orchestrator
        .health_check()
    )

    assert (
        health[
            "status"
        ]
        == "healthy"
    )

    assert (
        health[
            "registered_agents"
        ]
        == 1
    )
