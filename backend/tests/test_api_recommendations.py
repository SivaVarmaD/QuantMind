from fastapi import FastAPI
from fastapi.testclient import (
    TestClient,
)

from quantmind.api.auth import (
    AuthenticatedUser,
    UserRole,
)
from quantmind.api.routers.recommendations import (
    router,
)
from quantmind.decision_engine.schemas import (
    RecommendationResult,
)
from quantmind.domain.enums import (
    TradingSignal,
)


class FakeDecisionEngine:

    def recommend(
        self,
        inputs,
    ):

        return RecommendationResult(
            recommendation=(
                TradingSignal.BUY
            ),
            confidence=0.85,
            rationale=(
                "Test rationale"
            ),
            component_scores={
                "technical": 0.3,
                "sentiment": 0.2,
                "fundamental": 0.3,
                "macro": 0.2,
                "risk_factor": 0.9,
            },
        )


def override_auth():

    return AuthenticatedUser(
        username="analyst",
        role=UserRole.ANALYST,
    )


def override_engine():

    return FakeDecisionEngine()


def test_recommendation_health():

    app = FastAPI()

    app.include_router(
        router,
    )

    client = TestClient(
        app,
    )

    response = client.get(
        "/recommendations/health",
    )

    assert (
        response.status_code
        == 200
    )

    assert (
        response.json()[
            "status"
        ]
        == "healthy"
    )
