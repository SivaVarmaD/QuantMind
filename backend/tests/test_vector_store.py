import numpy as np
import pytest

from quantmind.storage.vector_store import (
    FaissVectorStore,
)


def test_add_and_count():

    store = FaissVectorStore(
        embedding_dimension=3,
    )

    store.add(
        identifier="doc_1",
        embedding=np.array(
            [1.0, 0.0, 0.0],
        ),
    )

    assert (
        store.count()
        == 1
    )


def test_similarity_search():

    store = FaissVectorStore(
        embedding_dimension=3,
    )

    store.add(
        identifier="buy",
        embedding=np.array(
            [1.0, 0.0, 0.0],
        ),
    )

    store.add(
        identifier="sell",
        embedding=np.array(
            [0.0, 1.0, 0.0],
        ),
    )

    results = store.search(
        embedding=np.array(
            [1.0, 0.0, 0.0],
        ),
        k=1,
    )

    assert (
        len(results)
        == 1
    )

    assert (
        results[0]
        .identifier
        == "buy"
    )


def test_metadata():

    store = FaissVectorStore(
        embedding_dimension=2,
    )

    store.add(
        identifier="doc",
        embedding=np.array(
            [1.0, 0.0],
        ),
        metadata={
            "source":
            "news",
        },
    )

    results = store.search(
        embedding=np.array(
            [1.0, 0.0],
        ),
    )

    assert (
        results[0]
        .metadata[
            "source"
        ]
        == "news"
    )


def test_dimension_validation():

    store = FaissVectorStore(
        embedding_dimension=3,
    )

    with pytest.raises(
        ValueError,
    ):

        store.add(
            identifier="bad",
            embedding=np.array(
                [1.0, 2.0],
            ),
        )


def test_clear():

    store = FaissVectorStore(
        embedding_dimension=3,
    )

    store.add(
        identifier="doc",
        embedding=np.array(
            [1.0, 0.0, 0.0],
        ),
    )

    store.clear()

    assert (
        store.count()
        == 0
    )


def test_health_check():

    store = FaissVectorStore(
        embedding_dimension=4,
    )

    health = (
        store.health_check()
    )

    assert (
        health["status"]
        == "healthy"
    )

    assert (
        health["backend"]
        == "faiss"
    )

    assert (
        health["dimension"]
        == 4
    )
