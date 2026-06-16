from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic import SecretStr
from pydantic import computed_field
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class Settings(BaseSettings):
    """
    Central application settings for QuantMind.

    Values are loaded from environment
    variables and optional `.env` files.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    #
    # Application
    #
    environment: Literal[
        "development",
        "testing",
        "staging",
        "production",
    ] = "development"

    debug: bool = False

    app_name: str = "QuantMind"

    app_version: str = "1.0.0"

    #
    # API
    #
    api_host: str = "0.0.0.0"

    api_port: int = Field(
        default=8000,
        ge=1,
        le=65535,
    )

    cors_origins: list[str] = Field(
        default_factory=lambda: ["*"],
    )

    #
    # Authentication
    #
    jwt_secret_key: SecretStr = SecretStr(
        "change-me",
    )

    jwt_algorithm: str = "HS256"

    jwt_expiration_minutes: int = Field(
        default=60,
        ge=1,
    )

    #
    # PostgreSQL
    #
    database_url: str = (
        "postgresql://postgres:"
        "postgres@localhost:5432/"
        "quantmind"
    )

    #
    # Redis
    #
    redis_host: str = "localhost"

    redis_port: int = Field(
        default=6379,
        ge=1,
        le=65535,
    )

    redis_db: int = Field(
        default=0,
        ge=0,
    )

    redis_password: (
        SecretStr | None
    ) = None

    #
    # Caching
    #
    # NOTE: cache_ttl_seconds and the redis_url property below are retained
    # for backwards compatibility with the earlier ``quantmind.config``
    # module that the market_data cache layer was written against.
    cache_ttl_seconds: int = Field(
        default=300,
        ge=0,
    )

    #
    # Vector Store
    #
    embedding_dimension: int = Field(
        default=384,
        gt=0,
    )

    #
    # Observability
    #
    log_level: Literal[
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL",
    ] = "INFO"

    metrics_enabled: bool = True

    tracing_enabled: bool = True

    #
    # Rate Limiting
    #
    requests_per_minute: int = Field(
        default=60,
        gt=0,
    )

    #
    # Orchestrator
    #
    max_retry_attempts: int = Field(
        default=3,
        gt=0,
    )

    retry_backoff_seconds: float = Field(
        default=1.0,
        gt=0,
    )

    @computed_field  # type: ignore[prop-decorator]
    @property
    def redis_url(
        self,
    ) -> str:
        """
        Compose a Redis URL from the
        individual connection settings.
        """

        if self.redis_password is not None:

            return (
                f"redis://:"
                f"{self.redis_password.get_secret_value()}"
                f"@{self.redis_host}:"
                f"{self.redis_port}/"
                f"{self.redis_db}"
            )

        return (
            f"redis://"
            f"{self.redis_host}:"
            f"{self.redis_port}/"
            f"{self.redis_db}"
        )

    @property
    def is_development(
        self,
    ) -> bool:

        return (
            self.environment
            == "development"
        )

    @property
    def is_testing(
        self,
    ) -> bool:

        return (
            self.environment
            == "testing"
        )

    @property
    def is_production(
        self,
    ) -> bool:

        return (
            self.environment
            == "production"
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    Cached settings provider used
    throughout the application.
    """

    return Settings()


def reset_settings_cache() -> None:
    """
    Clear cached settings.

    Primarily intended for tests.
    """

    get_settings.cache_clear()
