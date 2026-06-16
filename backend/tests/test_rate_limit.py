from quantmind.api.rate_limit import (
    RateLimiter,
)


def test_allow_requests():

    limiter = RateLimiter(
        requests_per_window=2,
        window_seconds=60,
    )

    assert (
        limiter.allow_request(
            "client",
        )
        is True
    )

    assert (
        limiter.allow_request(
            "client",
        )
        is True
    )


def test_reject_requests():

    limiter = RateLimiter(
        requests_per_window=2,
        window_seconds=60,
    )

    limiter.allow_request(
        "client",
    )

    limiter.allow_request(
        "client",
    )

    assert (
        limiter.allow_request(
            "client",
        )
        is False
    )


def test_different_clients():

    limiter = RateLimiter(
        requests_per_window=1,
        window_seconds=60,
    )

    assert (
        limiter.allow_request(
            "client_a",
        )
        is True
    )

    assert (
        limiter.allow_request(
            "client_b",
        )
        is True
    )


def test_reset():

    limiter = RateLimiter(
        requests_per_window=1,
        window_seconds=60,
    )

    limiter.allow_request(
        "client",
    )

    limiter.reset()

    assert (
        limiter.allow_request(
            "client",
        )
        is True
    )
