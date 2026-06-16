from __future__ import annotations

import os
import random

from locust import HttpUser
from locust import between
from locust import task


SYMBOLS = [
    "AAPL",
    "MSFT",
    "GOOGL",
    "AMZN",
    "NVDA",
    "META",
    "TSLA",
    "JPM",
    "AMD",
    "NFLX",
]


class QuantMindUser(HttpUser):

    wait_time = between(
        1,
        5,
    )

    host = os.getenv(
        "QUANTMIND_BASE_URL",
        "http://localhost:8000",
    )

    access_token: str | None = None

    def on_start(
        self,
    ) -> None:
        """
        Authenticate the simulated
        user before executing
        workloads.
        """

        username = os.getenv(
            "QUANTMIND_TEST_USER",
            "test@example.com",
        )

        password = os.getenv(
            "QUANTMIND_TEST_PASSWORD",
            "password",
        )

        response = self.client.post(
            "/auth/login",
            json={
                "username":
                    username,
                "password":
                    password,
            },
            name="/auth/login",
        )

        if response.status_code == 200:

            payload = (
                response.json()
            )

            self.access_token = (
                payload[
                    "access_token"
                ]
            )

            self.client.headers.update(
                {
                    "Authorization":
                        (
                            f"Bearer "
                            f"{self.access_token}"
                        ),
                },
            )

    @task(5)
    def generate_recommendation(
        self,
    ) -> None:
        """
        Simulate recommendation
        requests.
        """

        symbol = random.choice(
            SYMBOLS,
        )

        with self.client.post(
            "/recommendations",
            json={
                "symbol":
                    symbol,
            },
            name="/recommendations",
            catch_response=True,
        ) as response:

            if (
                response.status_code
                != 200
            ):

                response.failure(
                    (
                        "Recommendation "
                        "generation failed"
                    ),
                )

    @task(3)
    def retrieve_health(
        self,
    ) -> None:
        """
        Simulate operational
        dashboard traffic.
        """

        with self.client.get(
            "/health",
            name="/health",
            catch_response=True,
        ) as response:

            if (
                response.status_code
                != 200
            ):

                response.failure(
                    (
                        "Health endpoint "
                        "failed"
                    ),
                )

    @task(2)
    def execute_trade(
        self,
    ) -> None:
        """
        Simulate execution engine
        workloads.
        """

        symbol = random.choice(
            SYMBOLS,
        )

        with self.client.post(
            "/execution/orders",
            json={
                "symbol":
                    symbol,
                "side":
                    random.choice(
                        [
                            "BUY",
                            "SELL",
                        ],
                    ),
                "order_type":
                    "MARKET",
                "quantity":
                    random.randint(
                        1,
                        50,
                    ),
            },
            name="/execution/orders",
            catch_response=True,
        ) as response:

            if (
                response.status_code
                not in {
                    200,
                    201,
                }
            ):

                response.failure(
                    (
                        "Execution request "
                        "failed"
                    ),
                )

    @task(1)
    def inspect_traces(
        self,
    ) -> None:
        """
        Simulate workflow trace
        exploration.
        """

        with self.client.get(
            "/traces",
            name="/traces",
            catch_response=True,
        ) as response:

            if (
                response.status_code
                != 200
            ):

                response.failure(
                    (
                        "Trace retrieval "
                        "failed"
                    ),
                )
