import pytest

from quantmind.orchestrator.retries import (
    RetryConfiguration,
    RetryExecutor,
    RetryExhaustedError,
)


def test_successful_execution():

    executor = (
        RetryExecutor(
            RetryConfiguration(
                max_attempts=3,
                initial_delay_seconds=0,
                jitter=False,
            )
        )
    )

    result = executor.execute(
        lambda: 42,
    )

    assert result == 42


def test_retry_then_success():

    attempts = {
        "count": 0,
    }

    def operation():

        attempts["count"] += 1

        if (
            attempts["count"]
            < 3
        ):

            raise ValueError(
                "temporary failure"
            )

        return "success"

    executor = (
        RetryExecutor(
            RetryConfiguration(
                max_attempts=5,
                initial_delay_seconds=0,
                jitter=False,
            )
        )
    )

    result = executor.execute(
        operation,
        retry_on=(
            ValueError,
        ),
    )

    assert (
        result
        == "success"
    )

    assert (
        attempts["count"]
        == 3
    )


def test_retry_exhausted():

    executor = (
        RetryExecutor(
            RetryConfiguration(
                max_attempts=2,
                initial_delay_seconds=0,
                jitter=False,
            )
        )
    )

    with pytest.raises(
        RetryExhaustedError,
    ):

        executor.execute(
            lambda: (
                _ for _ in ()
            ).throw(
                ValueError(
                    "failure"
                )
            ),
            retry_on=(
                ValueError,
            ),
        )


def test_delay_calculation():

    executor = (
        RetryExecutor(
            RetryConfiguration(
                initial_delay_seconds=1,
                backoff_multiplier=2,
                max_delay_seconds=10,
                jitter=False,
            )
        )
    )

    assert (
        executor.calculate_delay(
            1,
        )
        == 1
    )

    assert (
        executor.calculate_delay(
            2,
        )
        == 2
    )

    assert (
        executor.calculate_delay(
            3,
        )
        == 4
    )


def test_delay_cap():

    executor = (
        RetryExecutor(
            RetryConfiguration(
                initial_delay_seconds=5,
                backoff_multiplier=3,
                max_delay_seconds=10,
                jitter=False,
            )
        )
    )

    assert (
        executor.calculate_delay(
            5,
        )
        == 10
    )


def test_retry_callback():

    retry_attempts = []

    def callback(
        attempt,
        exception,
    ):

        retry_attempts.append(
            attempt,
        )

    state = {
        "count": 0,
    }

    def operation():

        state["count"] += 1

        if (
            state["count"]
            < 3
        ):

            raise RuntimeError(
                "retry"
            )

        return "ok"

    executor = (
        RetryExecutor(
            RetryConfiguration(
                max_attempts=5,
                initial_delay_seconds=0,
                jitter=False,
            )
        )
    )

    result = (
        executor.execute_with_callback(
            operation,
            callback,
            retry_on=(
                RuntimeError,
            ),
        )
    )

    assert result == "ok"

    assert (
        retry_attempts
        == [1, 2]
    )
