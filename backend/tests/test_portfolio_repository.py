from quantmind.storage.postgres import (
    PostgreSQLManager,
)

from quantmind.storage.repositories.portfolios import (
    PortfolioRepository,
    PortfolioSnapshot,
)


def create_repository():

    manager = PostgreSQLManager(
        database_url=(
            "sqlite+pysqlite:///:memory:"
        ),
    )

    PortfolioSnapshot.metadata.create_all(
        manager.engine,
    )

    session = (
        manager._session_factory()
    )

    repository = (
        PortfolioRepository(
            session=session,
        )
    )

    return (
        repository,
        session,
    )


def create_snapshot(
    repository,
    portfolio_id="portfolio_001",
    cash=100000.0,
):

    return (
        repository.create_snapshot(
            portfolio_id=(
                portfolio_id
            ),
            cash=cash,
            total_market_value=5000.0,
            total_equity=(
                cash + 5000.0
            ),
            holdings={
                "AAPL": {
                    "quantity": 10,
                    "average_price": 150.0,
                },
            },
        )
    )


def test_create_snapshot():

    repository, session = (
        create_repository()
    )

    snapshot = (
        create_snapshot(
            repository,
        )
    )

    session.commit()

    assert (
        snapshot.id
        is not None
    )

    assert (
        snapshot.portfolio_id
        == "portfolio_001"
    )


def test_get_snapshot():

    repository, session = (
        create_repository()
    )

    created = (
        create_snapshot(
            repository,
        )
    )

    session.commit()

    retrieved = (
        repository.get(
            created.id,
        )
    )

    assert (
        retrieved
        is not None
    )

    assert (
        retrieved.cash
        == 100000.0
    )


def test_latest_snapshot():

    repository, session = (
        create_repository()
    )

    create_snapshot(
        repository,
        cash=50000.0,
    )

    latest = (
        create_snapshot(
            repository,
            cash=75000.0,
        )
    )

    session.commit()

    retrieved = (
        repository.latest(
            "portfolio_001",
        )
    )

    assert (
        retrieved
        is not None
    )

    assert (
        retrieved.id
        == latest.id
    )


def test_history():

    repository, session = (
        create_repository()
    )

    create_snapshot(
        repository,
    )

    create_snapshot(
        repository,
    )

    session.commit()

    history = (
        repository.history(
            "portfolio_001",
        )
    )

    assert (
        len(history)
        == 2
    )


def test_delete_snapshot():

    repository, session = (
        create_repository()
    )

    snapshot = (
        create_snapshot(
            repository,
        )
    )

    session.commit()

    deleted = (
        repository.delete(
            snapshot.id,
        )
    )

    session.commit()

    assert deleted is True

    assert (
        repository.get(
            snapshot.id,
        )
        is None
    )


def test_count():

    repository, session = (
        create_repository()
    )

    create_snapshot(
        repository,
    )

    create_snapshot(
        repository,
    )

    session.commit()

    assert (
        repository.count()
        == 2
    )
