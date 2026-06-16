from __future__ import annotations

import os
from typing import Mapping

from pydantic import SecretStr

from quantmind.config.settings import (
    Settings,
)


class SecretNotFoundError(
    KeyError,
):
    """
    Raised when a required secret
    cannot be resolved.
    """


class SecretManager:
    """
    Environment-based secret manager
    for QuantMind.

    Responsibilities:
    - Resolve secrets from environment
    - Provide typed secret access
    - Support test overrides
    """

    def __init__(
        self,
        environment: (
            Mapping[str, str]
            | None
        ) = None,
    ) -> None:

        self._environment = (
            environment
            if environment is not None
            else os.environ
        )

    def get(
        self,
        key: str,
        default: (
            str | None
        ) = None,
        required: bool = False,
    ) -> str | None:
        """
        Retrieve a secret value.
        """

        value = (
            self._environment.get(
                key,
                default,
            )
        )

        if (
            required
            and value is None
        ):

            raise SecretNotFoundError(
                f"Required secret "
                f"'{key}' not found."
            )

        return value

    def get_secret(
        self,
        key: str,
        default: (
            str | None
        ) = None,
        required: bool = False,
    ) -> SecretStr | None:
        """
        Retrieve a secret as a
        SecretStr instance.
        """

        value = self.get(
            key=key,
            default=default,
            required=required,
        )

        if value is None:

            return None

        return SecretStr(
            value,
        )

    def exists(
        self,
        key: str,
    ) -> bool:
        """
        Determine whether a secret
        exists.
        """

        return (
            key
            in self._environment
        )

    @classmethod
    def from_settings(
        cls,
        settings: Settings,
    ) -> "SecretManager":
        """
        Construct a secret manager
        from application settings.
        """

        return cls()


def load_application_secrets(
    settings: Settings,
) -> dict[
    str,
    SecretStr | None,
]:
    """
    Resolve secrets required by
    QuantMind services.
    """

    manager = (
        SecretManager
        .from_settings(
            settings,
        )
    )

    return {
        "jwt_secret_key": (
            manager.get_secret(
                "JWT_SECRET_KEY",
                default=(
                    settings
                    .jwt_secret_key
                    .get_secret_value()
                ),
            )
        ),
        "redis_password": (
            manager.get_secret(
                "REDIS_PASSWORD",
                default=(
                    settings
                    .redis_password
                    .get_secret_value()
                    if settings
                    .redis_password
                    is not None
                    else None
                ),
            )
        ),
    }
