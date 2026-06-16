from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel
from pydantic import Field


class AgentExecutionRecord(
    BaseModel,
):
    """
    Records the execution details
    of a single agent invocation.
    """

    agent_name: str

    started_at: datetime

    completed_at: (
        datetime | None
    ) = None

    status: str = "PENDING"

    attempts: int = 0

    output: (
        dict[str, Any]
        | None
    ) = None

    error: (
        str | None
    ) = None


class ExecutionTrace(
    BaseModel,
):
    """
    Represents a workflow execution
    trace.
    """

    workflow_id: str

    created_at: datetime

    records: list[
        AgentExecutionRecord
    ] = Field(
        default_factory=list,
    )

    metadata: dict[
        str,
        Any,
    ] = Field(
        default_factory=dict,
    )


class AgentRegistration(
    BaseModel,
):
    """
    Metadata describing an agent
    registered with the orchestrator.
    """

    name: str

    version: str = "1.0.0"

    description: str = ""

    enabled: bool = True


class WorkflowContext(
    BaseModel,
):
    """
    Shared state propagated between
    agents during execution.
    """

    request_id: str

    symbol: str

    payload: dict[
        str,
        Any,
    ] = Field(
        default_factory=dict,
    )
