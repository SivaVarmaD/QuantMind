from quantmind.storage.postgres import (
    PostgreSQLManager,
)

from quantmind.storage.repositories.traces import (
    TraceRecord,
    TraceRepository,
)


def create_repository():

    manager = PostgreSQLManager(
        database_url=(
            "sqlite+pysqlite:///:memory:"
        ),
    )

    TraceRecord.metadata.create_all(
        manager.engine,
    )

    session = (
        manager._session_factory()
    )

    repository = (
        TraceRepository(
            session=session,
        )
    )

    return (
        repository,
        session,
    )


def create_trace(
    repository,
    workflow_id="wf_001",
    request_id="req_001",
    symbol="AAPL",
):

    return repository.create(
        workflow_id=workflow_id,
        request_id=request_id,
        symbol=symbol,
        trace_data={
            "records": [
                {
                    "agent":
                    "technical",
                    "status":
                    "COMPLETED",
                },
            ],
        },
        metadata={
            "source":
            "orchestrator",
        },
    )


def test_create_trace():

    repository, session = (
        create_repository()
    )

    trace = create_trace(
        repository,
    )

    session.commit()

    assert (
        trace.id
        is not None
    )

    assert (
        trace.workflow_id
        == "wf_001"
    )


def test_get_by_workflow():

    repository, session = (
        create_repository()
    )

    create_trace(
        repository,
    )

    session.commit()

    retrieved = (
        repository.get_by_workflow(
            "wf_001",
        )
    )

    assert (
        retrieved
        is not None
    )

    assert (
        retrieved.request_id
        == "req_001"
    )


def test_list_by_symbol():

    repository, session = (
        create_repository()
    )

    create_trace(
        repository,
        workflow_id="wf_001",
    )

    create_trace(
        repository,
        workflow_id="wf_002",
    )

    session.commit()

    traces = (
        repository.list_by_symbol(
            "AAPL",
        )
    )

    assert (
        len(traces)
        == 2
    )


def test_list_by_request():

    repository, session = (
        create_repository()
    )

    create_trace(
        repository,
        workflow_id="wf_001",
        request_id="req_123",
    )

    create_trace(
        repository,
        workflow_id="wf_002",
        request_id="req_123",
    )

    session.commit()

    traces = (
        repository.list_by_request(
            "req_123",
        )
    )

    assert (
        len(traces)
        == 2
    )


def test_delete_trace():

    repository, session = (
        create_repository()
    )

    create_trace(
        repository,
        workflow_id="wf_delete",
    )

    session.commit()

    deleted = (
        repository.delete(
            "wf_delete",
        )
    )

    session.commit()

    assert deleted is True

    assert (
        repository.get_by_workflow(
            "wf_delete",
        )
        is None
    )


def test_count():

    repository, session = (
        create_repository()
    )

    create_trace(
        repository,
        workflow_id="wf_001",
    )

    create_trace(
        repository,
        workflow_id="wf_002",
    )

    session.commit()

    assert (
        repository.count()
        == 2
    )
