from __future__ import annotations

from typing import Any


class HealthAggregator:
    """
    Centralized health check registry.
    """

    def __init__(
        self,
    ) -> None:

        self._checks: dict[
            str,
            callable,
        ] = {}

    def register(
        self,
        name: str,
        check,
    ) -> None:

        self._checks[
            name
        ] = check

    def run(
        self,
    ) -> dict[str, Any]:

        components = {}

        overall = (
            "healthy"
        )

        for (
            name,
            check,
        ) in (
            self._checks.items()
        ):

            try:

                result = check()

            except Exception as exc:

                result = {
                    "status":
                    "unhealthy",
                    "error":
                    str(exc),
                }

            components[
                name
            ] = result

            if (
                result.get(
                    "status",
                )
                != "healthy"
            ):

                overall = (
                    "degraded"
                )

        return {
            "status":
            overall,
            "components":
            components,
        }
