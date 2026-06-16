from __future__ import annotations

import time

import requests


def test_get_account_summary(
    authenticated_session: requests.Session,
    base_url: str,
) -> None:
    """
    Validate retrieval of account
    summary information.
    """

    response = (
        authenticated_session.get(
            f"{base_url}/execution/summary",
        )
    )

    response.raise_for_status()

    payload = response.json()

    assert "cash" in payload

    assert "market_value" in payload

    assert "equity" in payload

    assert "positions" in payload

    assert "executions" in payload


def test_submit_market_order(
    authenticated_session: requests.Session,
    base_url: str,
    symbol: str,
) -> None:
    """
    Validate market order execution.
    """

    response = (
        authenticated_session.post(
            f"{base_url}/execution/orders",
            json={
                "symbol": symbol,
                "side": "BUY",
                "order_type": "MARKET",
                "quantity": 10,
            },
        )
    )

    response.raise_for_status()

    payload = response.json()

    assert (
        payload["symbol"]
        == symbol
    )

    assert (
        payload["side"]
        == "BUY"
    )

    assert (
        payload["quantity"]
        == 10
    )

    assert (
        payload["status"]
        in {
            "FILLED",
            "PENDING",
        }
    )

    assert (
        "execution_id"
        in payload
    )


def test_execution_history_updated(
    authenticated_session: requests.Session,
    base_url: str,
    symbol: str,
) -> None:
    """
    Validate execution persistence.
    """

    order_response = (
        authenticated_session.post(
            f"{base_url}/execution/orders",
            json={
                "symbol": symbol,
                "side": "BUY",
                "order_type": "MARKET",
                "quantity": 5,
            },
        )
    )

    order_response.raise_for_status()

    execution_id = (
        order_response.json()[
            "execution_id"
        ]
    )

    time.sleep(1)

    response = (
        authenticated_session.get(
            f"{base_url}/execution/history",
        )
    )

    response.raise_for_status()

    payload = response.json()

    assert isinstance(
        payload,
        list,
    )

    assert any(
        execution[
            "execution_id"
        ]
        == execution_id
        for execution in payload
    )


def test_portfolio_retrieval(
    authenticated_session: requests.Session,
    base_url: str,
) -> None:
    """
    Validate portfolio retrieval.
    """

    response = (
        authenticated_session.get(
            f"{base_url}/execution/portfolio",
        )
    )

    response.raise_for_status()

    payload = response.json()

    assert (
        "portfolio_id"
        in payload
    )

    assert (
        "cash"
        in payload
    )

    assert (
        "market_value"
        in payload
    )

    assert (
        "equity"
        in payload
    )

    assert (
        "positions"
        in payload
    )

    assert isinstance(
        payload["positions"],
        list,
    )


def test_invalid_order_rejected(
    authenticated_session: requests.Session,
    base_url: str,
    symbol: str,
) -> None:
    """
    Validate order request validation.
    """

    response = (
        authenticated_session.post(
            f"{base_url}/execution/orders",
            json={
                "symbol": symbol,
                "side": "BUY",
                "order_type": "MARKET",
                "quantity": -1,
            },
        )
    )

    assert response.status_code in {
        400,
        422,
    }
