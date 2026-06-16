from __future__ import annotations

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from quantmind.api.auth import (
    AuthenticatedUser,
    UserRole,
    require_roles,
)

from quantmind.api.rate_limit import (
    rate_limit,
)

from quantmind.orchestrator.traces import (
    TraceStore,
)

router = APIRouter(
    prefix="/traces",
    tags=["Traces"],
)

trace_store = TraceStore()


@router.get(
    "",
    summary=(
        "List workflow traces"
    ),
)
async def list_traces(
    _: AuthenticatedUser = Depends(
        require_roles(
            [
                UserRole.ADMIN,
                UserRole.ANALYST,
            ]
        )
    ),
    __=Depends(
        rate_limit(),
    ),
):
    """
    List all stored workflow traces.
    """

    workflows = (
        trace_store
        .list_workflows()
    )

    return {
        "count": len(
            workflows,
        ),
        "workflows": (
            workflows
        ),
    }


# NOTE: the static "/health" route is declared BEFORE the parameterized
# "/{workflow_id}" routes. FastAPI/Starlette matches routes in definition
# order with no static-over-dynamic priority, so declaring it afterwards
# would let "/{workflow_id}" capture "/traces/health" (workflow_id="health").
@router.get(
    "/health",
    summary=(
        "Trace subsystem health"
    ),
)
async def trace_health():
    """
    Health endpoint for the trace
    subsystem.
    """

    return {
        "service":
        "traces",
        "status":
        "healthy",
    }


@router.get(
    "/{workflow_id}",
    summary=(
        "Retrieve workflow trace"
    ),
)
async def get_trace(
    workflow_id: str,
    _: AuthenticatedUser = Depends(
        require_roles(
            [
                UserRole.ADMIN,
                UserRole.ANALYST,
                UserRole.VIEWER,
            ]
        )
    ),
    __=Depends(
        rate_limit(),
    ),
):
    """
    Retrieve an execution trace.
    """

    try:

        trace = (
            trace_store.load(
                workflow_id,
            )
        )

    except FileNotFoundError:

        raise HTTPException(
            status_code=(
                status
                .HTTP_404_NOT_FOUND
            ),
            detail=(
                "Workflow trace "
                "not found."
            ),
        )

    return trace.model_dump()


@router.get(
    "/{workflow_id}/metadata",
    summary=(
        "Retrieve workflow metadata"
    ),
)
async def get_trace_metadata(
    workflow_id: str,
    _: AuthenticatedUser = Depends(
        require_roles(
            [
                UserRole.ADMIN,
                UserRole.ANALYST,
                UserRole.VIEWER,
            ]
        )
    ),
    __=Depends(
        rate_limit(),
    ),
):
    """
    Retrieve metadata associated
    with a workflow trace.
    """

    try:

        return (
            trace_store
            .metadata(
                workflow_id,
            )
        )

    except FileNotFoundError:

        raise HTTPException(
            status_code=(
                status
                .HTTP_404_NOT_FOUND
            ),
            detail=(
                "Workflow trace "
                "not found."
            ),
        )


@router.delete(
    "/{workflow_id}",
    summary=(
        "Delete workflow trace"
    ),
)
async def delete_trace(
    workflow_id: str,
    _: AuthenticatedUser = Depends(
        require_roles(
            [
                UserRole.ADMIN,
            ]
        )
    ),
):
    """
    Delete a workflow trace.
    """

    if not (
        trace_store.exists(
            workflow_id,
        )
    ):

        raise HTTPException(
            status_code=(
                status
                .HTTP_404_NOT_FOUND
            ),
            detail=(
                "Workflow trace "
                "not found."
            ),
        )

    trace_store.delete(
        workflow_id,
    )

    return {
        "status":
        "deleted",
        "workflow_id":
        workflow_id,
    }
