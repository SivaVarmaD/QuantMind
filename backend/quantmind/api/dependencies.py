from __future__ import annotations

from functools import lru_cache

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


@lru_cache(maxsize=1)
def get_agent_registry() -> AgentRegistry:
    """
    Singleton AgentRegistry used by the
    application lifecycle.
    """

    return AgentRegistry()


@lru_cache(maxsize=1)
def get_orchestrator(
) -> LangGraphOrchestrator:
    """
    Singleton LangGraph orchestrator.
    """

    registry = (
        get_agent_registry()
    )

    return (
        LangGraphOrchestrator(
            registry=registry,
        )
    )


@lru_cache(maxsize=1)
def get_decision_engine(
) -> DecisionEngine:
    """
    Singleton decision engine used for
    recommendation generation.
    """

    return DecisionEngine()


@lru_cache(maxsize=1)
def get_backtesting_engine(
) -> BacktestEngine:
    """
    Singleton backtesting engine.
    """

    return BacktestEngine()


@lru_cache(maxsize=1)
def get_execution_simulator(
) -> ExecutionSimulator:
    """
    Singleton execution simulator.
    """

    return ExecutionSimulator()


def reset_dependencies() -> None:
    """
    Clear dependency caches.

    Intended primarily for tests.
    """

    get_agent_registry.cache_clear()

    get_orchestrator.cache_clear()

    get_decision_engine.cache_clear()

    get_backtesting_engine.cache_clear()

    get_execution_simulator.cache_clear()
