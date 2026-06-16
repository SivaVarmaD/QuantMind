from __future__ import annotations

import random
import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class RetryConfiguration:
    """
    Configuration for retry behavior.
    """

    max_attempts: int = 3

    initial_delay_seconds: float = 1.0

    backoff_multiplier: float = 2.0

    max_delay_seconds: float = 30.0

    jitter: bool = True


class RetryExhaustedError(
    RuntimeError,
):
    """
    Raised when retry attempts have
    been exhausted.
    """


class RetryExecutor:
    """
    Fault-tolerant retry executor
    used by the QuantMind orchestrator.
    """

    def __init__(
        self,
        configuration: (
            RetryConfiguration
            | None
        ) = None,
    ) -> None:

        self.configuration = (
            configuration
            if configuration is not None
            else RetryConfiguration()
        )

    def execute(
        self,
        operation: Callable[
            ...,
            Any,
        ],
        *args,
        retry_on: tuple[
            type[Exception],
            ...,
        ] = (Exception,),
        **kwargs,
    ) -> Any:
        """
        Execute an operation with
        retry semantics.
        """

        last_exception = None

        for attempt in range(
            1,
            self.configuration.max_attempts
            + 1,
        ):

            try:

                return operation(
                    *args,
                    **kwargs,
                )

            except retry_on as exc:

                last_exception = exc

                if (
                    attempt
                    >= self.configuration
                    .max_attempts
                ):

                    break

                delay = (
                    self.calculate_delay(
                        attempt,
                    )
                )

                time.sleep(
                    delay,
                )

        raise RetryExhaustedError(
            "Retry attempts exhausted."
        ) from last_exception

    def calculate_delay(
        self,
        attempt: int,
    ) -> float:
        """
        Compute exponential backoff
        delay.
        """

        delay = (
            self.configuration
            .initial_delay_seconds
            * (
                self.configuration
                .backoff_multiplier
                ** (attempt - 1)
            )
        )

        delay = min(
            delay,
            self.configuration
            .max_delay_seconds,
        )

        if (
            self.configuration
            .jitter
        ):

            delay *= random.uniform(
                0.8,
                1.2,
            )

        return delay

    def execute_with_callback(
        self,
        operation: Callable[
            ...,
            Any,
        ],
        on_retry: Callable[
            [int, Exception],
            None,
        ],
        *args,
        retry_on: tuple[
            type[Exception],
            ...,
        ] = (Exception,),
        **kwargs,
    ) -> Any:
        """
        Execute with retry callbacks.
        """

        last_exception = None

        for attempt in range(
            1,
            self.configuration.max_attempts
            + 1,
        ):

            try:

                return operation(
                    *args,
                    **kwargs,
                )

            except retry_on as exc:

                last_exception = exc

                on_retry(
                    attempt,
                    exc,
                )

                if (
                    attempt
                    >= self.configuration
                    .max_attempts
                ):

                    break

                time.sleep(
                    self.calculate_delay(
                        attempt,
                    )
                )

        raise RetryExhaustedError(
            "Retry attempts exhausted."
        ) from last_exception
