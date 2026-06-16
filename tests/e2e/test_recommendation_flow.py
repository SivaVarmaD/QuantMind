from __future__ import annotations

import time

import requests


def test_generate_recommendation(
    authenticated_session: requests.Session,
    base_url: str,
    symbol: str,
) -> None:
    """
    Validate end-to-end recommendation
    generation.
    """

    response = (
        authenticated_session.post(
            f"{base_url}/recommendations",
            json={
                "symbol": symbol,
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
        payload[
            "recommendation"
        ]
        in {
            "BUY",
            "HOLD",
            "SELL",
        }
    )

    assert (
        0.0
        <= payload[
            "confidence"
        ]
        <= 1.0
    )

    assert (
        isinstance(
            payload[
                "rationale"
            ],
            str,
        )
    )

    assert (
        isinstance(
            payload[
                "component_scores"
            ],
            dict,
        )
    )


def test_recommendation_history(
    authenticated_session: requests.Session,
    base_url: str,
    symbol: str,
) -> None:
    """
    Validate recommendation persistence.
    """

    authenticated_session.post(
        f"{base_url}/recommendations",
        json={
            "symbol": symbol,
        },
    ).raise_for_status()

    time.sleep(1)

    response = (
        authenticated_session.get(
            f"{base_url}/recommendations",
            params={
                "symbol": symbol,
            },
        )
    )

    response.raise_for_status()

    payload = response.json()

    assert isinstance(
        payload,
        list,
    )

    assert len(payload) >= 1

    latest = payload[0]

    assert (
        latest["symbol"]
        == symbol
    )

    assert (
        "recommendation"
        in latest
    )


def test_latest_recommendation_lookup(
    authenticated_session: requests.Session,
    base_url: str,
    symbol: str,
) -> None:
    """
    Validate retrieval of the most
    recent recommendation.
    """

    create_response = (
        authenticated_session.post(
            f"{base_url}/recommendations",
            json={
                "symbol": symbol,
            },
        )
    )

    create_response.raise_for_status()

    response = (
        authenticated_session.get(
            f"{base_url}/recommendations/{symbol}",
        )
    )

    response.raise_for_status()

    payload = response.json()

    assert (
        payload["symbol"]
        == symbol
    )

    assert (
        payload[
            "recommendation"
        ]
        in {
            "BUY",
            "HOLD",
            "SELL",
        }
    )


def test_invalid_symbol_returns_error(
    authenticated_session: requests.Session,
    base_url: str,
) -> None:
    """
    Validate request validation for
    malformed symbols.
    """

    response = (
        authenticated_session.post(
            f"{base_url}/recommendations",
            json={
                "symbol": "",
            },
        )
    )

    assert response.status_code in {
        400,
        422,
    }
