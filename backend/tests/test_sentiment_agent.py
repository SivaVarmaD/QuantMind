from quantmind.agents.sentiment.agent import (
    SentimentAnalysisAgent,
)
from quantmind.agents.sentiment.schemas import (
    SentimentDocument,
)
from quantmind.domain.agent_outputs import (
    SentimentOutput,
)
from quantmind.domain.enums import (
    SentimentLabel,
)


def sample_documents():

    return [
        SentimentDocument(
            source="News",
            content=(
                "The company reported "
                "record profits and "
                "strong growth."
            ),
            relevance_score=1.0,
        ),
        SentimentDocument(
            source="Reddit",
            content=(
                "Investors remain "
                "bullish about future "
                "performance."
            ),
            relevance_score=0.8,
        ),
        SentimentDocument(
            source="SEC",
            content=(
                "The company disclosed "
                "potential lawsuit risk."
            ),
            relevance_score=0.5,
        ),
    ]


def test_agent_analysis():

    agent = (
        SentimentAnalysisAgent()
    )

    recommendation = (
        agent.analyze(
            sample_documents(),
        )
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

    assert (
        len(
            recommendation.drivers
        )
        == 3
    )


def test_generate_output():

    agent = (
        SentimentAnalysisAgent()
    )

    output = (
        agent.generate_output(
            sample_documents(),
        )
    )

    assert isinstance(
        output,
        SentimentOutput,
    )

    assert (
        output.sentiment
        in SentimentLabel
    )


def test_driver_summary():

    agent = (
        SentimentAnalysisAgent()
    )

    summaries = (
        agent.summarize_drivers(
            sample_documents(),
        )
    )

    assert (
        len(summaries)
        == 3
    )

    assert all(
        isinstance(
            summary,
            str,
        )
        for summary in summaries
    )


def test_related_documents():

    agent = (
        SentimentAnalysisAgent()
    )

    results = (
        agent.retrieve_related_documents(
            query=(
                "strong earnings growth"
            ),
            documents=(
                sample_documents()
            ),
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


def test_health_check():

    agent = (
        SentimentAnalysisAgent()
    )

    health = (
        agent.health_check()
    )

    assert (
        health["status"]
        == "healthy"
    )

    assert (
        health["agent"]
        == "sentiment_analysis"
    )
