from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from quantmind.orchestrator.schemas import (
    ExecutionTrace,
)


class TraceStore:
    """
    Persistence layer for workflow
    execution traces.

    This implementation stores traces
    as JSON documents on disk and is
    designed to be replaced by database-
    backed implementations in production.
    """

    def __init__(
        self,
        directory: str = "./traces",
    ) -> None:

        self.directory = Path(
            directory,
        )

        self.directory.mkdir(
            parents=True,
            exist_ok=True,
        )

    def save(
        self,
        trace: ExecutionTrace,
    ) -> str:
        """
        Persist an execution trace.

        Returns:
            Path of the stored trace.
        """

        path = (
            self.directory
            / f"{trace.workflow_id}.json"
        )

        with path.open(
            "w",
            encoding="utf-8",
        ) as handle:

            json.dump(
                trace.model_dump(
                    mode="json",
                ),
                handle,
                indent=2,
            )

        return str(
            path,
        )

    def load(
        self,
        workflow_id: str,
    ) -> ExecutionTrace:
        """
        Load a trace from storage.
        """

        path = (
            self.directory
            / f"{workflow_id}.json"
        )

        if not path.exists():

            raise FileNotFoundError(
                f"Workflow trace "
                f"{workflow_id} "
                f"not found."
            )

        with path.open(
            "r",
            encoding="utf-8",
        ) as handle:

            payload = json.load(
                handle,
            )

        return ExecutionTrace(
            **payload,
        )

    def exists(
        self,
        workflow_id: str,
    ) -> bool:
        """
        Determine whether a workflow
        trace exists.
        """

        return (
            self.directory
            / f"{workflow_id}.json"
        ).exists()

    def delete(
        self,
        workflow_id: str,
    ) -> None:
        """
        Remove a workflow trace.
        """

        path = (
            self.directory
            / f"{workflow_id}.json"
        )

        if path.exists():

            path.unlink()

    def list_workflows(
        self,
    ) -> list[str]:
        """
        List all persisted workflows.
        """

        return sorted(
            file.stem
            for file in (
                self.directory.glob(
                    "*.json",
                )
            )
        )

    def metadata(
        self,
        workflow_id: str,
    ) -> dict[str, Any]:
        """
        Return lightweight metadata
        for a stored trace.
        """

        trace = self.load(
            workflow_id,
        )

        return {
            "workflow_id": (
                trace.workflow_id
            ),
            "created_at": (
                trace.created_at
            ),
            "records": len(
                trace.records,
            ),
            "metadata": (
                trace.metadata
            ),
        }

    def clear(
        self,
    ) -> None:
        """
        Remove all stored traces.
        """

        for file in (
            self.directory.glob(
                "*.json",
            )
        ):

            file.unlink()
