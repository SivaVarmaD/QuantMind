import pytest

from quantmind.orchestrator.registry import (
    AgentRegistry,
)


class MockAgent:

    def __call__(
        self,
        *args,
        **kwargs,
    ):

        return {
            "status": "ok",
        }


def test_register_agent():

    registry = (
        AgentRegistry()
    )

    agent = MockAgent()

    registry.register(
        name="technical",
        agent=agent,
        version="1.0.0",
        description=(
            "Technical analysis agent"
        ),
    )

    assert (
        registry.exists(
            "technical",
        )
        is True
    )

    assert len(
        registry,
    ) == 1


def test_duplicate_registration():

    registry = (
        AgentRegistry()
    )

    agent = MockAgent()

    registry.register(
        name="technical",
        agent=agent,
    )

    with pytest.raises(
        ValueError,
    ):

        registry.register(
            name="technical",
            agent=agent,
        )


def test_get_registered_agent():

    registry = (
        AgentRegistry()
    )

    agent = MockAgent()

    registry.register(
        name="technical",
        agent=agent,
    )

    retrieved = registry.get(
        "technical",
    )

    assert (
        retrieved is agent
    )


def test_get_unknown_agent():

    registry = (
        AgentRegistry()
    )

    with pytest.raises(
        KeyError,
    ):

        registry.get(
            "unknown",
        )


def test_disable_agent():

    registry = (
        AgentRegistry()
    )

    agent = MockAgent()

    registry.register(
        name="technical",
        agent=agent,
    )

    registry.disable(
        "technical",
    )

    metadata = (
        registry.metadata(
            "technical",
        )
    )

    assert (
        metadata.enabled
        is False
    )

    with pytest.raises(
        RuntimeError,
    ):

        registry.get(
            "technical",
        )


def test_enable_agent():

    registry = (
        AgentRegistry()
    )

    agent = MockAgent()

    registry.register(
        name="technical",
        agent=agent,
    )

    registry.disable(
        "technical",
    )

    registry.enable(
        "technical",
    )

    retrieved = registry.get(
        "technical",
    )

    assert (
        retrieved is agent
    )


def test_unregister_agent():

    registry = (
        AgentRegistry()
    )

    agent = MockAgent()

    registry.register(
        name="technical",
        agent=agent,
    )

    registry.unregister(
        "technical",
    )

    assert (
        registry.exists(
            "technical",
        )
        is False
    )


def test_list_agents():

    registry = (
        AgentRegistry()
    )

    registry.register(
        name="technical",
        agent=MockAgent(),
    )

    registry.register(
        name="sentiment",
        agent=MockAgent(),
    )

    agents = (
        registry.list_agents()
    )

    assert (
        len(agents)
        == 2
    )


def test_list_enabled_agents():

    registry = (
        AgentRegistry()
    )

    registry.register(
        name="technical",
        agent=MockAgent(),
    )

    registry.register(
        name="sentiment",
        agent=MockAgent(),
    )

    registry.disable(
        "sentiment",
    )

    agents = (
        registry.list_agents(
            include_disabled=False,
        )
    )

    assert (
        len(agents)
        == 1
    )

    assert (
        agents[0].name
        == "technical"
    )


def test_clear_registry():

    registry = (
        AgentRegistry()
    )

    registry.register(
        name="technical",
        agent=MockAgent(),
    )

    registry.register(
        name="macro",
        agent=MockAgent(),
    )

    registry.clear()

    assert len(
        registry,
    ) == 0

    assert (
        registry.exists(
            "technical",
        )
        is False
    )
