from __future__ import annotations

import json
from pathlib import Path

import pytest


DEFAULT_THRESHOLDS = {
    "recommendations": {
        "p95_latency_ms": 2000,
        "error_rate": 0.01,
    },
    "execution": {
        "p95_latency_ms": 1000,
        "error_rate": 0.005,
    },
    "health": {
        "p95_latency_ms": 250,
        "error_rate": 0.0,
    },
    "traces": {
        "p95_latency_ms": 750,
        "error_rate": 0.01,
    },
}


@pytest.fixture
def locust_results(
) -> dict:
    """
    Load Locust statistics exported
    as JSON.

    Expected location:
    tests/performance/results.json
    """

    results_path = (
        Path(__file__)
        .parent
        / "results.json"
    )

    if (
        not results_path.exists()
    ):

        pytest.skip(
            (
                "Performance "
                "results.json "
                "not found."
            ),
        )

    with results_path.open(
        "r",
        encoding="utf-8",
    ) as file:

        return json.load(
            file,
        )


@pytest.mark.performance
@pytest.mark.parametrize(
    (
        "endpoint,"
        "thresholds"
    ),
    DEFAULT_THRESHOLDS.items(),
)
def test_latency_thresholds(
    endpoint: str,
    thresholds: dict,
    locust_results: dict,
) -> None:
    """
    Ensure p95 latency remains
    within production targets.
    """

    metrics = (
        locust_results
        .get(endpoint)
    )

    assert (
        metrics
        is not None
    ), (
        f"Missing metrics "
        f"for {endpoint}"
    )

    assert (
        metrics[
            "p95_latency_ms"
        ]
        <= thresholds[
            "p95_latency_ms"
        ]
    ), (
        f"{endpoint} "
        f"exceeded "
        f"latency target."
    )


@pytest.mark.performance
@pytest.mark.parametrize(
    (
        "endpoint,"
        "thresholds"
    ),
    DEFAULT_THRESHOLDS.items(),
)
def test_error_rates(
    endpoint: str,
    thresholds: dict,
    locust_results: dict,
) -> None:
    """
    Ensure endpoint error rates
    remain within acceptable
    limits.
    """

    metrics = (
        locust_results
        .get(endpoint)
    )

    assert (
        metrics
        is not None
    )

    assert (
        metrics[
            "error_rate"
        ]
        <= thresholds[
            "error_rate"
        ]
    ), (
        f"{endpoint} "
        f"exceeded "
        f"error budget."
    )


@pytest.mark.performance
def test_minimum_throughput(
    locust_results: dict,
) -> None:
    """
    Validate overall system
    throughput expectations.
    """

    total_rps = (
        locust_results.get(
            "summary",
            {},
        ).get(
            "requests_per_second",
            0,
        )
    )

    assert (
        total_rps >= 50
    ), (
        "QuantMind failed "
        "minimum throughput "
        "requirements."
    )


@pytest.mark.performance
def test_recommendation_capacity(
    locust_results: dict,
) -> None:
    """
    Validate recommendation
    engine scalability targets.
    """

    recommendation_rps = (
        locust_results.get(
            "recommendations",
            {},
        ).get(
            "requests_per_second",
            0,
        )
    )

    assert (
        recommendation_rps
        >= 20
    ), (
        "Recommendation "
        "throughput below "
        "target."
    )
