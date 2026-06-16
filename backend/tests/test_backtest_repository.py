from quantmind.storage.postgres import (
    PostgreSQLManager,
)

from quantmind.storage.repositories.backtests import (
    BacktestRecord,
    BacktestRepository,
)


def create_repository():

    manager = PostgreSQLManager(
        database_url=(
            "sqlite+pysqlite:///:memory:"
        ),
    )

    BacktestRecord.metadata.create_all(
        manager.engine,
    )

    session = (
        manager._session_factory()
    )

    return (
        BacktestRepository(
            session,
        ),
        session,
    )


def create_backtest(
    repository,
):

    return repository.create(
        symbol="AAPL",
        strategy_name="RSI",
        total_return=0.25,
        sharpe_ratio=1.4,
        sortino_ratio=1.8,
        maximum_drawdown=0.12,
        win_rate=0.63,
        cagr=0.18,
        volatility=0.22,
        alpha=0.05,
        beta=0.94,
        trade_count=25,
        report={
            "summary":
            "Positive results",
        },
    )


def test_create_backtest():

    repository, session = (
        create_repository()
    )

    record = create_backtest(
        repository,
    )

    session.commit()

    assert (
        record.id
        is not None
    )

    assert (
        record.symbol
        == "AAPL"
    )


def test_get_backtest():

    repository, session = (
        create_repository()
    )

    created = create_backtest(
        repository,
    )

    session.commit()

    retrieved = repository.get(
        created.id,
    )

    assert (
        retrieved
        is not None
    )

    assert (
        retrieved.strategy_name
        == "RSI"
    )


def test_latest_for_symbol():

    repository, session = (
        create_repository()
    )

    create_backtest(
        repository,
    )

    session.commit()

    latest = (
        repository
        .latest_for_symbol(
            "AAPL",
        )
    )

    assert (
        latest
        is not None
    )

    assert (
        latest.symbol
        == "AAPL"
    )


def test_count():

    repository, session = (
        create_repository()
    )

    create_backtest(
        repository,
    )

    create_backtest(
        repository,
    )

    session.commit()

    assert (
        repository.count()
        == 2
    )


def test_delete():

    repository, session = (
        create_repository()
    )

    created = create_backtest(
        repository,
    )

    session.commit()

    deleted = (
        repository.delete(
            created.id,
        )
    )

    session.commit()

    assert deleted is True

    assert (
        repository.get(
            created.id,
        )
        is None
    )
