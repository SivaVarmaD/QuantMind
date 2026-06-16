from fastapi import FastAPI
from fastapi.testclient import TestClient

from quantmind.api.auth import (
    AuthenticatedUser,
    UserRole,
    get_current_user,
)
from quantmind.api.dependencies import (
    get_execution_simulator,
)
from quantmind.api.routers.execution import (
    router,
)
from quantmind.execution.schemas import (
    AccountState,
    SimulationResult,
)


class MockExecutionSimulator:
    """
    Mock execution simulator used for
    API testing.
    """

    def __init__(self):

        self.orders = []

        self.reset_called = False

    def submit_order(
        self,
        order,
    ):

        self.orders.append(
            order,
        )

        return order

    def process_market_update(
        self,
        symbol,
        market_price,
        timestamp=None,
    ):

        return []

    def account_summary(
        self,
        market_prices=None,
    ):

        return {
            "cash": 100000.0,
            "market_value": 5000.0,
            "equity": 105000.0,
            "positions": 1,
            "executions": 2,
        }

    def simulation_result(
        self,
        market_prices=None,
    ):

        return SimulationResult(
            executions=[],
            account_state=AccountState(
                cash=100000.0,
                positions={},
                total_market_value=0.0,
                total_equity=100000.0,
            ),
            filled_orders=0,
            rejected_orders=0,
        )

    def reset(
        self,
        initial_cash=100000.0,
    ):

        self.orders.clear()

        self.reset_called = True


def override_current_user():

    return AuthenticatedUser(
        username="admin",
        role=UserRole.ADMIN,
    )


mock_simulator = (
    MockExecutionSimulator()
)


def override_execution_simulator():

    return mock_simulator


def create_client():

    app = FastAPI()

    app.include_router(
        router,
    )

    app.dependency_overrides[
        get_current_user
    ] = override_current_user

    app.dependency_overrides[
        get_execution_simulator
    ] = (
        override_execution_simulator
    )

    return TestClient(
        app,
    )


def test_execution_health():

    client = create_client()

    response = client.get(
        "/execution/health",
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
        == "execution"
    )


def test_submit_market_order():

    client = create_client()

    payload = {
        "symbol": "AAPL",
        "side": "BUY",
        "order_type": "MARKET",
        "quantity": 10,
    }

    response = client.post(
        "/execution/orders",
        json=payload,
    )

    assert (
        response.status_code
        == 200
    )

    body = response.json()

    assert (
        body["status"]
        == "PENDING"
    )

    assert (
        "order_id"
        in body
    )


def test_process_market_update():

    client = create_client()

    payload = {
        "symbol": "AAPL",
        "market_price": 150.0,
    }

    response = client.post(
        "/execution/market-update",
        json=payload,
    )

    assert (
        response.status_code
        == 200
    )

    body = response.json()

    assert (
        body["count"]
        == 0
    )


def test_account_summary():

    client = create_client()

    response = client.get(
        "/execution/account",
    )

    assert (
        response.status_code
        == 200
    )

    body = response.json()

    assert (
        body["cash"]
        == 100000.0
    )

    assert (
        body["equity"]
        == 105000.0
    )


def test_reset_simulator():

    client = create_client()

    response = client.post(
        "/execution/reset",
    )

    assert (
        response.status_code
        == 200
    )

    body = response.json()

    assert (
        body["status"]
        == "reset"
    )

    assert (
        mock_simulator.reset_called
        is True
    )
