from quantmind.storage.postgres import (
    PostgreSQLManager,
)

from quantmind.storage.repositories.recommendations import (
    RecommendationRecord,
    RecommendationRepository,
)


def create_repository():

    manager = PostgreSQLManager(
        database_url=(
            "sqlite+pysqlite:///:memory:"
        ),
    )

    RecommendationRecord.metadata.create_all(
        manager.engine,
    )

    session = (
        manager._session_factory()
    )

    return (
        RecommendationRepository(
            session,
        ),
        session,
    )


def test_create_recommendation():

    repository, session = (
        create_repository()
    )

    record = repository.create(
        symbol="AAPL",
        recommendation="BUY",
        confidence=0.85,
        rationale="Strong signals.",
        component_scores={
            "technical": 0.3,
        },
    )

    session.commit()

    assert record.id is not None

    assert (
        record.symbol
        == "AAPL"
    )


def test_get_recommendation():

    repository, session = (
        create_repository()
    )

    created = repository.create(
        symbol="MSFT",
        recommendation="HOLD",
        confidence=0.6,
        rationale="Mixed outlook.",
        component_scores={},
    )

    session.commit()

    retrieved = repository.get(
        created.id,
    )

    assert (
        retrieved is not None
    )

    assert (
        retrieved.recommendation
        == "HOLD"
    )


def test_count():

    repository, session = (
        create_repository()
    )

    repository.create(
        symbol="AAPL",
        recommendation="BUY",
        confidence=0.9,
        rationale="Positive.",
        component_scores={},
    )

    repository.create(
        symbol="GOOG",
        recommendation="SELL",
        confidence=0.7,
        rationale="Negative.",
        component_scores={},
    )

    session.commit()

    assert (
        repository.count()
        == 2
    )
