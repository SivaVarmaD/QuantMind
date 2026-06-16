from datetime import datetime
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

from quantmind.api.auth import (
    AuthenticatedUser,
    UserRole,
    get_current_user,
)
from quantmind.api.routers import traces
from quantmind.api.routers.traces import (
    router,
)
from quantmind.orchestrator.schemas import (
    ExecutionTrace,
)


def override_admin_user():

    return AuthenticatedUser(
        username="admin",
        role=UserRole.ADMIN,
    )


class MockTraceStore:
    """
    In-memory trace store used for
    API tests.
    """

    def __init__(
        self,
    ) -> None:

        self._traces = {
            "wf_001": ExecutionTrace(
                workflow_id="wf_001",
                created_at=(
                    datetime.utcnow()
                ),
                metadata={
                    "symbol": "AAPL",
                },
            ),
        }

    def list_workflows(
        self,
    ) -> list[str]:

        return list(
            self._traces.keys()
        )

    def load(
        self,
        workflow_id: str,
    ) -> ExecutionTrace:

        if (
            workflow_id
            not in self._traces
        ):

            raise FileNotFoundError

        return self._traces[
            workflow_id
        ]

    def metadata(
        self,
        workflow_id: str,
    ) -> dict:

        trace = self.load(
            workflow_id,
        )

        return {
            "workflow_id": (
                trace.workflow_id
            ),
            "created_at": (
                trace.created_at
                .isoformat()
            ),
            "records": len(
                trace.records,
            ),
            "metadata": (
                trace.metadata
            ),
        }

    def exists(
        self,
        workflow_id: str,
    ) -> bool:

        return (
            workflow_id
            in self._traces
        )

    def delete(
        self,
        workflow_id: str,
    ) -> None:

        del self._traces[
            workflow_id
        ]


def create_client():

    app = FastAPI()

    app.include_router(
        router,
    )

    app.dependency_overrides[
        get_current_user
    ] = (
        override_admin_user
    )

    traces.trace_store = (
        MockTraceStore()
    )

    return TestClient(
        app,
    )


def test_trace_health():

    client = create_client()

    response = client.get(
        "/traces/health",
    )

    assert (
        response.status_code
        == 200
    )

    body = response.json()

    assert (
        body["status"]
        == "healthy"
    )

    assert (
        body["service"]
        == "traces"
    )


def test_list_traces():

    client = create_client()

    response = client.get(
        "/traces",
    )

    assert (
        response.status_code
        == 200
    )

    body = response.json()

    assert (
        body["count"]
        == 1
    )

    assert (
        body["workflows"]
        == ["wf_001"]
    )


def test_get_trace():

    client = create_client()

    response = client.get(
        "/traces/wf_001",
    )

    assert (
        response.status_code
        == 200
    )

    body = response.json()

    assert (
        body["workflow_id"]
        == "wf_001"
    )


def test_get_trace_metadata():

    client = create_client()

    response = client.get(
        "/traces/wf_001/metadata",
    )

    assert (
        response.status_code
        == 200
    )

    body = response.json()

    assert (
        body["workflow_id"]
        == "wf_001"
    )

    assert (
        body["metadata"][
            "symbol"
        ]
        == "AAPL"
    )


def test_delete_trace():

    client = create_client()

    response = client.delete(
        "/traces/wf_001",
    )

    assert (
        response.status_code
        == 200
    )

    body = response.json()

    assert (
        body["status"]
        == "deleted"
    )

    response = client.get(
        "/traces/wf_001",
    )

    assert (
        response.status_code
        == 404
    )


def test_trace_not_found():

    client = create_client()

    response = client.get(
        "/traces/unknown",
    )

    assert (
        response.status_code
        == 404
    )
