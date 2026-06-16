from fastapi import FastAPI
from fastapi.testclient import (
    TestClient,
)

from quantmind.api.routers.health import (
    router,
)


def create_client():

    app = FastAPI()

    app.include_router(
        router,
    )

    return TestClient(
        app,
    )


def test_health():

    client = create_client()

    response = client.get(
        "/health",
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


def test_liveness():

    client = create_client()

    response = client.get(
        "/health/live",
    )

    assert (
        response.status_code
        == 200
    )

    assert (
        response.json()
        ==
        {
            "status": "alive",
        }
    )


def test_version():

    client = create_client()

    response = client.get(
        "/health/version",
    )

    assert (
        response.status_code
        == 200
    )

    payload = response.json()

    assert (
        payload["service"]
        == "quantmind"
    )

    assert (
        payload["version"]
        == "1.0.0"
    )
