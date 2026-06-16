from quantmind.api.dependencies import (
    get_agent_registry,
    get_backtesting_engine,
    get_decision_engine,
    get_execution_simulator,
    get_orchestrator,
    reset_dependencies,
)

from quantmind.backtesting.engine import (
    BacktestEngine,
)

from quantmind.decision_engine.engine import (
    DecisionEngine,
)

from quantmind.execution.simulator import (
    ExecutionSimulator,
)

from quantmind.orchestrator.langgraph_builder import (
    LangGraphOrchestrator,
)

from quantmind.orchestrator.registry import (
    AgentRegistry,
)


def test_registry_singleton():

    registry_1 = (
        get_agent_registry()
    )

    registry_2 = (
        get_agent_registry()
    )

    assert (
        registry_1
        is registry_2
    )


def test_orchestrator_singleton():

    orchestrator_1 = (
        get_orchestrator()
    )

    orchestrator_2 = (
        get_orchestrator()
    )

    assert (
        orchestrator_1
        is orchestrator_2
    )


def test_decision_engine_singleton():

    engine_1 = (
        get_decision_engine()
    )

    engine_2 = (
        get_decision_engine()
    )

    assert (
        engine_1
        is engine_2
    )


def test_backtesting_engine_singleton():

    engine_1 = (
        get_backtesting_engine()
    )

    engine_2 = (
        get_backtesting_engine()
    )

    assert (
        engine_1
        is engine_2
    )


def test_execution_simulator_singleton():

    simulator_1 = (
        get_execution_simulator()
    )

    simulator_2 = (
        get_execution_simulator()
    )

    assert (
        simulator_1
        is simulator_2
    )


def test_dependency_types():

    assert isinstance(
        get_agent_registry(),
        AgentRegistry,
    )

    assert isinstance(
        get_orchestrator(),
        LangGraphOrchestrator,
    )

    assert isinstance(
        get_decision_engine(),
        DecisionEngine,
    )

    assert isinstance(
        get_backtesting_engine(),
        BacktestEngine,
    )

    assert isinstance(
        get_execution_simulator(),
        ExecutionSimulator,
    )


def test_reset_dependencies():

    registry = (
        get_agent_registry()
    )

    reset_dependencies()

    new_registry = (
        get_agent_registry()
    )

    assert (
        registry
        is not new_registry
    )
