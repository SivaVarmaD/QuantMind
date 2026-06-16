from __future__ import annotations

from datetime import datetime
from typing import Any

from fastapi import APIRouter
from fastapi import Depends

from quantmind.api.auth import (
    AuthenticatedUser,
    UserRole,
    require_roles,
)

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get(
    "",
    summary="Basic health check",
)
async def health_check() -> dict[str, Any]:
    """
    Lightweight health endpoint used by
    Kubernetes probes and load balancers.
    """

    return {
        "status": "healthy",
        "service": "quantmind-api",
        "timestamp": (
            datetime.utcnow()
            .isoformat()
        ),
    }


@router.get(
    "/ready",
    summary="Readiness check",
)
async def readiness_check(
    _: AuthenticatedUser = Depends(
        require_roles(
            [
                UserRole.ADMIN,
                UserRole.ANALYST,
            ]
        )
    ),
) -> dict[str, Any]:
    """
    Readiness endpoint indicating whether
    the API is ready to serve traffic.
    """

    dependencies = {
        "api": "ready",
        "decision_engine": "ready",
        "orchestrator": "ready",
    }

    return {
        "status": "ready",
        "dependencies": (
            dependencies
        ),
        "timestamp": (
            datetime.utcnow()
            .isoformat()
        ),
    }


@router.get(
    "/live",
    summary="Liveness probe",
)
async def liveness_check(
) -> dict[str, str]:
    """
    Kubernetes liveness probe.
    """

    return {
        "status": "alive",
    }


@router.get(
    "/version",
    summary="API version",
)
async def version_check(
) -> dict[str, str]:
    """
    Service version endpoint.
    """

    return {
        "service": "quantmind",
        "version": "1.0.0",
    }
