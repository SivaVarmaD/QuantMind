from __future__ import annotations

from typing import Any

from langgraph.graph import END
from langgraph.graph import START
from langgraph.graph import StateGraph

from quantmind.orchestrator.registry import (
    AgentRegistry,
)

from quantmind.orchestrator.retries import (
    RetryExecutor,
)

from quantmind.orchestrator.state import (
    OrchestratorState,
)


class LangGraphOrchestrator:
    """
    LangGraph-based multi-agent orchestrator.

    Responsibilities:
    - Agent workflow construction
    - State propagation
    - Retry integration
    - Execution tracing
    """

    DEFAULT_FLOW = [
        "technical",
        "sentiment",
        "fundamental",
        "macro",
        "risk",
    ]

    def __init__(
        self,
        registry: AgentRegistry,
        retry_executor: (
            RetryExecutor | None
        ) = None,
    ) -> None:

        self.registry = registry

        self.retry_executor = (
            retry_executor
            if retry_executor is not None
            else RetryExecutor()
        )

    def build(
        self,
        workflow: (
            list[str] | None
        ) = None,
    ):

        workflow = (
            workflow
            or self.DEFAULT_FLOW
        )

        graph = StateGraph(
            OrchestratorState,
        )

        for agent_name in workflow:

            graph.add_node(
                agent_name,
                self._node(
                    agent_name,
                ),
            )

        graph.add_edge(
            START,
            workflow[0],
        )

        for current, nxt in zip(
            workflow[:-1],
            workflow[1:],
        ):

            graph.add_edge(
                current,
                nxt,
            )

        graph.add_edge(
            workflow[-1],
            END,
        )

        return graph.compile()

    def run(
        self,
        state: OrchestratorState,
        workflow: (
            list[str] | None
        ) = None,
    ) -> OrchestratorState:

        application = self.build(
            workflow,
        )

        return application.invoke(
            state,
        )

    def _node(
        self,
        agent_name: str,
    ):

        def execute(
            state: OrchestratorState,
        ) -> OrchestratorState:

            state.start_agent(
                agent_name,
            )

            agent = (
                self.registry.get(
                    agent_name,
                )
            )

            try:

                result = (
                    self.retry_executor.execute(
                        agent,
                        state.context,
                    )
                )

                if not isinstance(
                    result,
                    dict,
                ):

                    result = {
                        "result": result,
                    }

                state.complete_agent(
                    agent_name,
                    result,
                )

                state.update_context(
                    agent_name,
                    result,
                )

            except Exception as exc:

                state.fail_agent(
                    agent_name,
                    str(exc),
                )

                raise

            return state

        return execute

    def health_check(
        self,
    ) -> dict[str, Any]:

        return {
            "component":
            "langgraph_orchestrator",
            "status":
            "healthy",
            "registered_agents":
            len(
                self.registry,
            ),
        }
