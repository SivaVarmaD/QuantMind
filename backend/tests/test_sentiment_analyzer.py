import pytest

from quantmind.agents.sentiment.analyzer import (
    SentimentAnalyzer,
)
from quantmind.agents.sentiment.schemas import (
    SentimentDocument,
)
from quantmind.domain.enums import (
    SentimentLabel,
)


@pytest.fixture
def sample_documents():

    return [
        SentimentDocument(
            source="News",
            content=(
                "The company reported "
                "strong growth and "
                "record profits."
            ),
            relevance_score=1.0,
        ),
        SentimentDocument(
            source="Reddit",
            content=(
                "Investors remain "
                "bullish about the "
                "company outlook."
            ),
            relevance_score=0.8,
        ),
        SentimentDocument(
            source="SEC Filing",
            content=(
                "The company faces "
                "lawsuit risk and "
                "possible decline."
            ),
            relevance_score=0.5,
        ),
    ]


def test_sentiment_analysis(
    sample_documents,
):

    analyzer = (
        SentimentAnalyzer()
    )

    (
        document_results,
        recommendation,
    ) = analyzer.analyze_documents(
        sample_documents,
    )

    assert (
        len(document_results)
        == 3
    )

    assert (
        recommendation.sentiment
        in SentimentLabel
    )

    assert (
        0.0
        <= recommendation.confidence
        <= 1.0
    )


def test_empty_documents():

    analyzer = (
        SentimentAnalyzer()
    )

    with pytest.raises(
        ValueError
    ):

        analyzer.analyze_documents(
            [],
        )


def test_driver_generation(
    sample_documents,
):

    analyzer = (
        SentimentAnalyzer()
    )

    (
        _,
        recommendation,
    ) = analyzer.analyze_documents(
        sample_documents,
    )

    assert (
        len(
            recommendation.drivers
        )
        == 3
    )
