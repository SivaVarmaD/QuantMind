from fastapi import FastAPI
from fastapi.testclient import (
    TestClient,
)

from quantmind.api.auth import (
    AuthenticatedUser,
    UserRole,
    get_current_user,
)

from quantmind.api.dependencies import (
    get_backtesting_engine,
)

from quantmind.api.routers.backtesting import (
    router,
)

from quantmind.backtesting.schemas import (
    BacktestResult,
    PerformanceMetrics,
)


class MockBacktestingEngine:

    def run(
        self,
        market_data,
        signals,
        symbol,
        position_size,
    ):

        return BacktestResult(
            trades=[],
            portfolio_history=[],
            metrics=PerformanceMetrics(
                sharpe_ratio=1.2,
                sortino_ratio=1.4,
                maximum_drawdown=0.15,
                cagr=0.18,
                win_rate=0.62,
                volatility=0.22,
                alpha=0.04,
                beta=0.91,
            ),
            total_return=0.24,
        )


class MockReportGenerator:

    def generate_full_report(
        self,
        result,
    ):

        return {
            "summary": {
                "total_return": (
                    result.total_return
                ),
            },
        }


def override_user():

    return AuthenticatedUser(
        username="analyst",
        role=UserRole.ANALYST,
    )


def override_engine():

    return MockBacktestingEngine()


def create_client():

    app = FastAPI()

    app.include_router(
        router,
    )

    app.dependency_overrides[
        get_current_user
    ] = override_user

    app.dependency_overrides[
        get_backtesting_engine
    ] = override_engine

    return TestClient(
        app,
    )


def test_backtesting_health():

    client = create_client()

    response = client.get(
        "/backtesting/health",
    )

    assert (
        response.status_code
        == 200
    )

    payload = response.json()

    assert (
        payload["status"]
        == "healthy"
    )

    assert (
        payload["service"]
        == "backtesting"
    )


def test_backtest_endpoint():

    client = create_client()

    payload = {
        "symbol": "AAPL",
        "market_data": [
            {
                "timestamp":
                "2025-01-01T00:00:00",
                "close": 100,
            },
            {
                "timestamp":
                "2025-01-02T00:00:00",
                "close": 105,
            },
        ],
        "signals": [
            "BUY",
            "SELL",
        ],
        "position_size": 10,
    }

    response = client.post(
        "/backtesting",
        json=payload,
    )

    assert (
        response.status_code
        == 200
    )

    body = response.json()

    assert (
        body["symbol"]
        == "AAPL"
    )

    assert (
        body["total_return"]
        == 0.24
    )

    assert (
        "metrics"
        in body
    )


def test_invalid_request():

    client = create_client()

    payload = {
        "symbol": "AAPL",
        "market_data": [],
        "signals": [],
        "position_size": -10,
    }

    response = client.post(
        "/backtesting",
        json=payload,
    )

    assert (
        response.status_code
        == 422
    )
