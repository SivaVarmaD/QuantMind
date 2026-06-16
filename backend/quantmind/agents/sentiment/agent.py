from __future__ import annotations

from quantmind.agents.sentiment.analyzer import (
    SentimentAnalyzer,
)
from quantmind.agents.sentiment.embeddings import (
    EmbeddingService,
)
from quantmind.agents.sentiment.schemas import (
    SentimentDocument,
    SentimentRecommendation,
)
from quantmind.domain.agent_outputs import (
    SentimentOutput,
)


class SentimentAnalysisAgent:
    """
    Agent responsible for aggregating
    sentiment signals from multiple
    information sources.
    """

    name = "sentiment_analysis"

    def __init__(
        self,
    ) -> None:

        self.analyzer = (
            SentimentAnalyzer()
        )

        self.embedding_service = (
            EmbeddingService()
        )

    def analyze(
        self,
        documents: list[
            SentimentDocument
        ],
    ) -> SentimentRecommendation:
        """
        Analyze a collection of
        financial documents.
        """

        (
            _,
            recommendation,
        ) = (
            self.analyzer
            .analyze_documents(
                documents,
            )
        )

        return recommendation

    def generate_output(
        self,
        documents: list[
            SentimentDocument
        ],
    ) -> SentimentOutput:
        """
        Produce the standardized
        orchestrator output.
        """

        recommendation = (
            self.analyze(
                documents,
            )
        )

        return SentimentOutput(
            sentiment=(
                recommendation
                .sentiment
            ),
            confidence=(
                recommendation
                .confidence
            ),
            explanation=(
                recommendation
                .explanation
            ),
        )

    def summarize_drivers(
        self,
        documents: list[
            SentimentDocument
        ],
    ) -> list[str]:
        """
        Return concise explanations
        of the primary sentiment
        drivers.
        """

        recommendation = (
            self.analyze(
                documents,
            )
        )

        return [
            driver.explanation
            for driver in (
                recommendation
                .drivers
            )
        ]

    def retrieve_related_documents(
        self,
        query: str,
        documents: list[
            SentimentDocument
        ],
        top_k: int = 3,
    ) -> list[
        tuple[str, float]
    ]:
        """
        Retrieve semantically
        related documents.
        """

        return (
            self.embedding_service
            .most_similar(
                query=query,
                candidates=[
                    doc.content
                    for doc in documents
                ],
                top_k=top_k,
            )
        )

    def health_check(
        self,
    ) -> dict:

        return {
            "agent": self.name,
            "status": "healthy",
        }
