from __future__ import annotations

import os

import pytest
import requests


DEFAULT_BASE_URL = (
    "http://localhost:8000"
)


@pytest.fixture(scope="session")
def base_url() -> str:
    """
    Base URL for the QuantMind API.
    """

    return os.getenv(
        "QUANTMIND_BASE_URL",
        DEFAULT_BASE_URL,
    )


@pytest.fixture(scope="session")
def api_session() -> requests.Session:
    """
    Shared HTTP session used by
    end-to-end tests.
    """

    session = requests.Session()

    session.headers.update(
        {
            "Content-Type":
                "application/json",
            "Accept":
                "application/json",
        },
    )

    yield session

    session.close()


@pytest.fixture(scope="session")
def authenticated_session(
    api_session: requests.Session,
    base_url: str,
) -> requests.Session:
    """
    Authenticated session for
    protected endpoints.
    """

    username = os.getenv(
        "QUANTMIND_TEST_USER",
        "test@example.com",
    )

    password = os.getenv(
        "QUANTMIND_TEST_PASSWORD",
        "password",
    )

    response = api_session.post(
        f"{base_url}/auth/login",
        json={
            "username":
                username,
            "password":
                password,
        },
    )

    response.raise_for_status()

    payload = response.json()

    access_token = payload[
        "access_token"
    ]

    api_session.headers.update(
        {
            "Authorization":
                f"Bearer {access_token}",
        },
    )

    return api_session


@pytest.fixture(scope="session", autouse=True)
def verify_application_health(
    api_session: requests.Session,
    base_url: str,
) -> None:
    """
    Ensure the application is
    healthy before executing the
    E2E suite.
    """

    response = api_session.get(
        f"{base_url}/health",
    )

    response.raise_for_status()

    payload = response.json()

    assert payload[
        "status"
    ] in {
        "healthy",
        "degraded",
    }


def pytest_addoption(
    parser: pytest.Parser,
) -> None:
    """
    Register E2E-specific pytest
    command-line options.
    """

    parser.addoption(
        "--symbol",
        action="store",
        default="AAPL",
        help=(
            "Ticker symbol used "
            "for E2E workflows."
        ),
    )


@pytest.fixture
def symbol(
    request: pytest.FixtureRequest,
) -> str:
    """
    Retrieve the configured
    symbol for E2E scenarios.
    """

    return str(
        request.config.getoption(
            "--symbol",
        ),
    ).upper()
