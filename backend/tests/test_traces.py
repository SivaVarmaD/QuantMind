from datetime import datetime

from quantmind.orchestrator.schemas import (
    ExecutionTrace,
)

from quantmind.orchestrator.traces import (
    TraceStore,
)


def create_trace():

    return ExecutionTrace(
        workflow_id="wf_001",
        created_at=datetime.utcnow(),
    )


def test_save_and_load(
    tmp_path,
):

    store = TraceStore(
        directory=str(
            tmp_path,
        )
    )

    trace = create_trace()

    store.save(
        trace,
    )

    loaded = store.load(
        "wf_001",
    )

    assert (
        loaded.workflow_id
        == "wf_001"
    )


def test_exists(
    tmp_path,
):

    store = TraceStore(
        directory=str(
            tmp_path,
        )
    )

    trace = create_trace()

    store.save(
        trace,
    )

    assert (
        store.exists(
            "wf_001",
        )
        is True
    )


def test_delete(
    tmp_path,
):

    store = TraceStore(
        directory=str(
            tmp_path,
        )
    )

    store.save(
        create_trace(),
    )

    store.delete(
        "wf_001",
    )

    assert (
        store.exists(
            "wf_001",
        )
        is False
    )


def test_list_workflows(
    tmp_path,
):

    store = TraceStore(
        directory=str(
            tmp_path,
        )
    )

    store.save(
        create_trace(),
    )

    workflows = (
        store.list_workflows()
    )

    assert (
        workflows
        == ["wf_001"]
    )


def test_clear(
    tmp_path,
):

    store = TraceStore(
        directory=str(
            tmp_path,
        )
    )

    store.save(
        create_trace(),
    )

    store.clear()

    assert (
        len(
            store.list_workflows()
        )
        == 0
    )
