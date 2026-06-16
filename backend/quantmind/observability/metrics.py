from __future__ import annotations

import time
from contextlib import contextmanager
from typing import Generator

from prometheus_client import Counter
from prometheus_client import Gauge
from prometheus_client import Histogram
from prometheus_client import generate_latest


REQUEST_COUNT = Counter(
    "quantmind_api_requests_total",
    "Total number of API requests",
    ["method", "endpoint", "status"],
)

REQUEST_LATENCY = Histogram(
    "quantmind_api_request_duration_seconds",
    "API request latency",
    ["method", "endpoint"],
)

AGENT_EXECUTIONS = Counter(
    "quantmind_agent_executions_total",
    "Total number of agent executions",
    ["agent", "status"],
)

AGENT_LATENCY = Histogram(
    "quantmind_agent_execution_duration_seconds",
    "Agent execution duration",
    ["agent"],
)

RECOMMENDATIONS_GENERATED = Counter(
    "quantmind_recommendations_total",
    "Total recommendations generated",
    ["recommendation"],
)

ACTIVE_WORKFLOWS = Gauge(
    "quantmind_active_workflows",
    "Currently active workflows",
)


class MetricsCollector:
    """
    Prometheus metrics collector for
    QuantMind services.
    """

    @staticmethod
    def record_request(
        method: str,
        endpoint: str,
        status: int,
    ) -> None:

        REQUEST_COUNT.labels(
            method=method,
            endpoint=endpoint,
            status=str(status),
        ).inc()

    @staticmethod
    @contextmanager
    def track_request_latency(
        method: str,
        endpoint: str,
    ) -> Generator[None, None, None]:

        start = time.perf_counter()

        try:

            yield

        finally:

            duration = (
                time.perf_counter()
                - start
            )

            REQUEST_LATENCY.labels(
                method=method,
                endpoint=endpoint,
            ).observe(duration)

    @staticmethod
    def record_agent_execution(
        agent: str,
        status: str,
    ) -> None:

        AGENT_EXECUTIONS.labels(
            agent=agent,
            status=status,
        ).inc()

    @staticmethod
    @contextmanager
    def track_agent_latency(
        agent: str,
    ) -> Generator[None, None, None]:

        start = time.perf_counter()

        try:

            yield

        finally:

            duration = (
                time.perf_counter()
                - start
            )

            AGENT_LATENCY.labels(
                agent=agent,
            ).observe(duration)

    @staticmethod
    def record_recommendation(
        recommendation: str,
    ) -> None:

        RECOMMENDATIONS_GENERATED.labels(
            recommendation=recommendation,
        ).inc()

    @staticmethod
    def increment_workflows() -> None:

        ACTIVE_WORKFLOWS.inc()

    @staticmethod
    def decrement_workflows() -> None:

        ACTIVE_WORKFLOWS.dec()

    @staticmethod
    def export() -> bytes:
        """
        Export Prometheus metrics.
        """

        return generate_latest()
