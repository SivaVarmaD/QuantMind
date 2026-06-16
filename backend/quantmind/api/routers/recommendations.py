from __future__ import annotations

from fastapi import APIRouter
from fastapi import Depends
from pydantic import BaseModel
from pydantic import Field

from quantmind.api.auth import (
    AuthenticatedUser,
    UserRole,
    require_roles,
)
from quantmind.api.dependencies import (
    get_decision_engine,
)
from quantmind.api.rate_limit import (
    rate_limit,
)
from quantmind.decision_engine.engine import (
    DecisionEngine,
)
from quantmind.decision_engine.schemas import (
    DecisionInputs,
)

router = APIRouter(
    prefix="/recommendations",
    tags=["Recommendations"],
)


class RecommendationRequest(
    BaseModel,
):
    """
    Request payload for generating
    recommendations.
    """

    symbol: str = Field(
        min_length=1,
        max_length=20,
    )

    decision_inputs: (
        DecisionInputs
    )


@router.post(
    "",
    summary=(
        "Generate trading "
        "recommendation"
    ),
)
async def generate_recommendation(
    request: (
        RecommendationRequest
    ),
    _: AuthenticatedUser = Depends(
        require_roles(
            [
                UserRole.ADMIN,
                UserRole.ANALYST,
            ]
        )
    ),
    __= Depends(
        rate_limit(),
    ),
    engine: DecisionEngine = Depends(
        get_decision_engine,
    ),
):
    """
    Generate an explainable BUY /
    SELL / HOLD recommendation.
    """

    result = engine.recommend(
        request.decision_inputs,
    )

    return {
        "symbol": (
            request.symbol
            .upper()
        ),
        "recommendation": (
            result
        ),
    }


@router.get(
    "/health",
    summary=(
        "Recommendation "
        "service health"
    ),
)
async def recommendation_health():
    """
    Health endpoint for the
    recommendation subsystem.
    """

    return {
        "service":
        "recommendations",
        "status":
        "healthy",
    }
