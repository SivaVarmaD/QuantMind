from __future__ import annotations

from collections.abc import Callable

from quantmind.orchestrator.schemas import (
    AgentRegistration,
)


class AgentRegistry:
    """
    Central registry used by the
    QuantMind orchestrator.

    Responsibilities:
    - Agent registration
    - Agent discovery
    - Enable / disable agents
    - Metadata management
    """

    def __init__(
        self,
    ) -> None:

        self._agents: dict[
            str,
            Callable,
        ] = {}

        self._metadata: dict[
            str,
            AgentRegistration,
        ] = {}

    def register(
        self,
        name: str,
        agent: Callable,
        version: str = "1.0.0",
        description: str = "",
    ) -> None:
        """
        Register an agent.
        """

        if name in self._agents:

            raise ValueError(
                f"Agent '{name}' "
                f"already registered."
            )

        self._agents[
            name
        ] = agent

        self._metadata[
            name
        ] = AgentRegistration(
            name=name,
            version=version,
            description=description,
        )

    def unregister(
        self,
        name: str,
    ) -> None:
        """
        Remove an agent from the registry.
        """

        if name not in self._agents:

            raise KeyError(
                f"Unknown agent "
                f"'{name}'."
            )

        del self._agents[
            name
        ]

        del self._metadata[
            name
        ]

    def get(
        self,
        name: str,
    ) -> Callable:
        """
        Retrieve an agent instance.
        """

        if name not in self._agents:

            raise KeyError(
                f"Unknown agent "
                f"'{name}'."
            )

        metadata = (
            self._metadata[
                name
            ]
        )

        if not metadata.enabled:

            raise RuntimeError(
                f"Agent '{name}' "
                f"is disabled."
            )

        return self._agents[
            name
        ]

    def metadata(
        self,
        name: str,
    ) -> AgentRegistration:
        """
        Retrieve agent metadata.
        """

        if (
            name
            not in self._metadata
        ):

            raise KeyError(
                f"Unknown agent "
                f"'{name}'."
            )

        return self._metadata[
            name
        ]

    def enable(
        self,
        name: str,
    ) -> None:
        """
        Enable an agent.
        """

        metadata = (
            self.metadata(
                name,
            )
        )

        metadata.enabled = True

    def disable(
        self,
        name: str,
    ) -> None:
        """
        Disable an agent.
        """

        metadata = (
            self.metadata(
                name,
            )
        )

        metadata.enabled = False

    def list_agents(
        self,
        include_disabled: bool = True,
    ) -> list[
        AgentRegistration
    ]:
        """
        List registered agents.
        """

        registrations = list(
            self._metadata.values()
        )

        if include_disabled:

            return registrations

        return [
            registration
            for registration in (
                registrations
            )
            if registration.enabled
        ]

    def exists(
        self,
        name: str,
    ) -> bool:
        """
        Determine whether an agent
        is registered.
        """

        return (
            name
            in self._agents
        )

    def clear(
        self,
    ) -> None:
        """
        Remove all agents.
        """

        self._agents.clear()

        self._metadata.clear()

    def __len__(
        self,
    ) -> int:

        return len(
            self._agents,
        )
