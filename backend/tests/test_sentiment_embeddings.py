from quantmind.agents.sentiment.embeddings import (
    EmbeddingService,
)


def test_encode():

    service = (
        EmbeddingService()
    )

    embeddings = (
        service.encode(
            [
                "market sentiment",
                "strong earnings growth",
            ]
        )
    )

    assert (
        embeddings.shape[0]
        == 2
    )


def test_similarity():

    service = (
        EmbeddingService()
    )

    similarity = (
        service.similarity(
            (
                "strong earnings growth"
            ),
            (
                "record profits and growth"
            ),
        )
    )

    assert (
        -1.0
        <= similarity
        <= 1.0
    )


def test_most_similar():

    service = (
        EmbeddingService()
    )

    results = (
        service.most_similar(
            query=(
                "positive earnings"
            ),
            candidates=[
                (
                    "record profits"
                ),
                (
                    "major lawsuit"
                ),
                (
                    "strong revenue growth"
                ),
            ],
            top_k=2,
        )
    )

    assert (
        len(results)
        == 2
    )

    assert all(
        len(result) == 2
        for result in results
    )
