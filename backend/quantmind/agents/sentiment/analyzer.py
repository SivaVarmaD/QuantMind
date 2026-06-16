from __future__ import annotations

from collections import Counter

from quantmind.agents.sentiment.schemas import (
    DocumentSentiment,
    SentimentDocument,
    SentimentDriver,
    SentimentRecommendation,
)
from quantmind.agents.sentiment.utils import (
    lexicon_sentiment,
)
from quantmind.domain.enums import (
    SentimentLabel,
)


class SentimentAnalyzer:
    """
    Aggregates sentiment across multiple
    financial documents.
    """

    def analyze_documents(
        self,
        documents: list[
            SentimentDocument
        ],
    ) -> tuple[
        list[DocumentSentiment],
        SentimentRecommendation,
    ]:

        if not documents:
            raise ValueError(
                "No documents provided."
            )

        document_results = []

        weighted_scores = []

        drivers = []

        sentiment_counts = (
            Counter()
        )

        for document in documents:

            sentiment, confidence = (
                lexicon_sentiment(
                    document.content
                )
            )

            document_results.append(
                DocumentSentiment(
                    source=document.source,
                    sentiment=sentiment,
                    confidence=confidence,
                )
            )

            sentiment_counts[
                sentiment
            ] += 1

            weighted_scores.append(
                (
                    sentiment,
                    confidence
                    * document.relevance_score,
                )
            )

            drivers.append(
                SentimentDriver(
                    topic=document.source,
                    sentiment=sentiment,
                    explanation=(
                        f"{document.source} "
                        f"exhibited "
                        f"{sentiment.value.lower()} "
                        f"sentiment."
                    ),
                )
            )

        final_sentiment = (
            self._aggregate(
                weighted_scores
            )
        )

        overall_confidence = (
            self._confidence(
                weighted_scores,
                final_sentiment,
            )
        )

        explanation = (
            f"Aggregated "
            f"{len(documents)} "
            f"documents. "
            f"Positive="
            f"{sentiment_counts[SentimentLabel.POSITIVE]}, "
            f"Negative="
            f"{sentiment_counts[SentimentLabel.NEGATIVE]}, "
            f"Neutral="
            f"{sentiment_counts[SentimentLabel.NEUTRAL]}."
        )

        recommendation = (
            SentimentRecommendation(
                sentiment=(
                    final_sentiment
                ),
                confidence=(
                    overall_confidence
                ),
                explanation=(
                    explanation
                ),
                drivers=drivers,
            )
        )

        return (
            document_results,
            recommendation,
        )

    @staticmethod
    def _aggregate(
        weighted_scores,
    ) -> SentimentLabel:

        totals = {
            SentimentLabel.POSITIVE: 0.0,
            SentimentLabel.NEGATIVE: 0.0,
            SentimentLabel.NEUTRAL: 0.0,
        }

        for (
            sentiment,
            score,
        ) in weighted_scores:

            totals[
                sentiment
            ] += score

        return max(
            totals,
            key=totals.get,
        )

    @staticmethod
    def _confidence(
        weighted_scores,
        final_sentiment,
    ) -> float:

        total_weight = sum(
            score
            for _, score
            in weighted_scores
        )

        if total_weight == 0:
            return 0.50

        winning_weight = sum(
            score
            for sentiment, score
            in weighted_scores
            if sentiment
            == final_sentiment
        )

        return round(
            winning_weight
            / total_weight,
            2,
        )
