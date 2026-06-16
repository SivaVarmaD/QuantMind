from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from quantmind.config.settings import (
    Settings,
)


EnvironmentName = Literal[
    "development",
    "testing",
    "staging",
    "production",
]


@dataclass(frozen=True, slots=True)
class EnvironmentProfile:
    """
    Environment-specific configuration
    overrides for QuantMind deployments.
    """

    name: EnvironmentName

    debug: bool

    log_level: str

    metrics_enabled: bool

    tracing_enabled: bool

    requests_per_minute: int

    max_retry_attempts: int


ENVIRONMENT_PROFILES: dict[
    EnvironmentName,
    EnvironmentProfile,
] = {
    "development": EnvironmentProfile(
        name="development",
        debug=True,
        log_level="DEBUG",
        metrics_enabled=True,
        tracing_enabled=True,
        requests_per_minute=300,
        max_retry_attempts=1,
    ),
    "testing": EnvironmentProfile(
        name="testing",
        debug=False,
        log_level="WARNING",
        metrics_enabled=False,
        tracing_enabled=False,
        requests_per_minute=10_000,
        max_retry_attempts=1,
    ),
    "staging": EnvironmentProfile(
        name="staging",
        debug=False,
        log_level="INFO",
        metrics_enabled=True,
        tracing_enabled=True,
        requests_per_minute=120,
        max_retry_attempts=2,
    ),
    "production": EnvironmentProfile(
        name="production",
        debug=False,
        log_level="INFO",
        metrics_enabled=True,
        tracing_enabled=True,
        requests_per_minute=60,
        max_retry_attempts=3,
    ),
}


def get_environment_profile(
    environment: EnvironmentName,
) -> EnvironmentProfile:
    """
    Retrieve profile for the specified
    deployment environment.
    """

    return ENVIRONMENT_PROFILES[
        environment
    ]


def apply_environment_profile(
    settings: Settings,
) -> Settings:
    """
    Apply environment-specific overrides
    to a Settings instance.
    """

    profile = (
        get_environment_profile(
            settings.environment,
        )
    )

    return settings.model_copy(
        update={
            "debug": (
                profile.debug
            ),
            "log_level": (
                profile.log_level
            ),
            "metrics_enabled": (
                profile.metrics_enabled
            ),
            "tracing_enabled": (
                profile.tracing_enabled
            ),
            "requests_per_minute": (
                profile.requests_per_minute
            ),
            "max_retry_attempts": (
                profile.max_retry_attempts
            ),
        },
    )


def supported_environments(
) -> list[str]:
    """
    Return all supported deployment
    environments.
    """

    return sorted(
        ENVIRONMENT_PROFILES.keys(),
    )
