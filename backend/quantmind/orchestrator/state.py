from __future__ import annotations

from datetime import datetime
from uuid import uuid4

from quantmind.orchestrator.schemas import (
    AgentExecutionRecord,
    ExecutionTrace,
    WorkflowContext,
)


class OrchestratorState:
    """
    Mutable workflow state used by the
    QuantMind multi-agent orchestrator.

    Responsibilities:
    - Maintain workflow context
    - Track execution traces
    - Store agent outputs
    - Propagate state between agents
    """

    def __init__(
        self,
        context: WorkflowContext,
    ) -> None:

        self.context = context

        self.trace = ExecutionTrace(
            workflow_id=str(
                uuid4(),
            ),
            created_at=datetime.utcnow(),
            metadata={
                "request_id": (
                    context.request_id
                ),
                "symbol": (
                    context.symbol
                ),
            },
        )

        self.outputs: dict[
            str,
            dict,
        ] = {}

    def start_agent(
        self,
        agent_name: str,
    ) -> AgentExecutionRecord:
        """
        Record the start of an
        agent execution.
        """

        record = (
            AgentExecutionRecord(
                agent_name=agent_name,
                started_at=(
                    datetime.utcnow()
                ),
                status="RUNNING",
                attempts=1,
            )
        )

        self.trace.records.append(
            record,
        )

        return record

    def complete_agent(
        self,
        agent_name: str,
        output: dict,
    ) -> None:
        """
        Record successful agent
        completion.
        """

        record = self._latest_record(
            agent_name,
        )

        record.completed_at = (
            datetime.utcnow()
        )

        record.status = (
            "COMPLETED"
        )

        record.output = output

        self.outputs[
            agent_name
        ] = output

    def fail_agent(
        self,
        agent_name: str,
        error: str,
    ) -> None:
        """
        Record agent failure.
        """

        record = self._latest_record(
            agent_name,
        )

        record.completed_at = (
            datetime.utcnow()
        )

        record.status = "FAILED"

        record.error = error

    def retry_agent(
        self,
        agent_name: str,
    ) -> AgentExecutionRecord:
        """
        Record a retry attempt.
        """

        previous = (
            self._latest_record(
                agent_name,
            )
        )

        record = (
            AgentExecutionRecord(
                agent_name=agent_name,
                started_at=(
                    datetime.utcnow()
                ),
                status="RUNNING",
                attempts=(
                    previous.attempts
                    + 1
                ),
            )
        )

        self.trace.records.append(
            record,
        )

        return record

    def output(
        self,
        agent_name: str,
    ) -> dict | None:
        """
        Retrieve an agent output.
        """

        return self.outputs.get(
            agent_name,
        )

    def execution_trace(
        self,
    ) -> ExecutionTrace:
        """
        Return workflow trace.
        """

        return self.trace

    def update_context(
        self,
        key: str,
        value,
    ) -> None:
        """
        Propagate state through
        workflow execution.
        """

        self.context.payload[
            key
        ] = value

    def context_value(
        self,
        key: str,
        default=None,
    ):

        return (
            self.context.payload.get(
                key,
                default,
            )
        )

    def workflow_summary(
        self,
    ) -> dict:
        """
        Generate summary statistics
        for the workflow.
        """

        completed = sum(
            1
            for record in (
                self.trace.records
            )
            if (
                record.status
                == "COMPLETED"
            )
        )

        failed = sum(
            1
            for record in (
                self.trace.records
            )
            if (
                record.status
                == "FAILED"
            )
        )

        running = sum(
            1
            for record in (
                self.trace.records
            )
            if (
                record.status
                == "RUNNING"
            )
        )

        return {
            "workflow_id": (
                self.trace.workflow_id
            ),
            "completed": completed,
            "failed": failed,
            "running": running,
            "outputs": len(
                self.outputs,
            ),
        }

    def _latest_record(
        self,
        agent_name: str,
    ) -> AgentExecutionRecord:

        for record in reversed(
            self.trace.records,
        ):

            if (
                record.agent_name
                == agent_name
            ):

                return record

        raise ValueError(
            f"No execution record "
            f"found for agent "
            f"{agent_name}."
        )
