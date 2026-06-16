from __future__ import annotations

import numpy as np

from quantmind.decision_engine.ensemble import (
    WeightedEnsemble,
)

from quantmind.decision_engine.meta_learning import (
    MetaLearningClassifier,
)

from quantmind.decision_engine.schemas import (
    AgentWeights,
    DecisionInputs,
    RecommendationResult,
)

from quantmind.decision_engine.weighting import (
    aggregate_score,
    weighted_component_scores,
)

from quantmind.domain.enums import (
    Outlook,
    SentimentLabel,
    TradingSignal,
)


class DecisionEngine:
    """
    Final recommendation engine for QuantMind.

    Supports:
    - Weighted ensemble aggregation
    - Optional meta-learning stacking
    - Explainable rationale generation
    """

    def __init__(
        self,
        weights: AgentWeights | None = None,
        use_meta_learning: bool = False,
        meta_classifier: (
            MetaLearningClassifier | None
        ) = None,
    ) -> None:

        self.weights = (
            weights
            if weights is not None
            else AgentWeights()
        )

        self.ensemble = (
            WeightedEnsemble(
                weights=self.weights,
            )
        )

        self.use_meta_learning = (
            use_meta_learning
        )

        self.meta_classifier = (
            meta_classifier
            if meta_classifier is not None
            else MetaLearningClassifier()
        )

    def recommend(
        self,
        inputs: DecisionInputs,
    ) -> RecommendationResult:
        """
        Generate the final recommendation.
        """

        signal, confidence, scores = (
            self.ensemble.predict(
                inputs,
            )
        )

        if (
            self.use_meta_learning
            and self.meta_classifier.is_trained
        ):

            signal = (
                self._meta_predict(
                    inputs,
                )
            )

        rationale = (
            self.ensemble.rationale(
                inputs=inputs,
                component_scores=scores,
                signal=signal,
            )
        )

        return RecommendationResult(
            recommendation=signal,
            confidence=confidence,
            rationale=rationale,
            component_scores=scores,
        )

    def train_meta_classifier(
        self,
        features: np.ndarray,
        labels: np.ndarray,
    ) -> dict[str, float]:
        """
        Train the meta-learning layer.
        """

        return (
            self.meta_classifier.train(
                features,
                labels,
            )
        )

    def health_check(
        self,
    ) -> dict:
        """
        Health information used by
        orchestrator monitoring.
        """

        return {
            "engine": "decision_engine",
            "ensemble": "healthy",
            "meta_learning_enabled": (
                self.use_meta_learning
            ),
            "meta_learning_trained": (
                self.meta_classifier.is_trained
            ),
        }

    def build_feature_vector(
        self,
        inputs: DecisionInputs,
    ) -> np.ndarray:
        """
        Convert agent outputs into a
        feature vector suitable for
        meta-learning models.
        """

        sentiment_mapping = {
            SentimentLabel.POSITIVE: 1,
            SentimentLabel.NEUTRAL: 0,
            SentimentLabel.NEGATIVE: -1,
        }

        macro_mapping = {
            Outlook.BULLISH: 1,
            Outlook.NEUTRAL: 0,
            Outlook.BEARISH: -1,
        }

        technical_mapping = {
            TradingSignal.BUY: 1,
            TradingSignal.HOLD: 0,
            TradingSignal.SELL: -1,
        }

        features = np.array(
            [
                technical_mapping[
                    inputs.technical.signal
                ],
                inputs.technical.confidence,
                sentiment_mapping[
                    inputs.sentiment.sentiment
                ],
                inputs.sentiment.confidence,
                inputs.fundamental.score
                / 100.0,
                macro_mapping[
                    inputs.macro.outlook
                ],
                inputs.macro.confidence,
                inputs.risk.allocation_suggestion,
            ],
            dtype=np.float32,
        )

        return features.reshape(
            1,
            -1,
        )

    def ensemble_score(
        self,
        inputs: DecisionInputs,
    ) -> float:
        """
        Return raw ensemble score.
        """

        scores = (
            weighted_component_scores(
                inputs,
                self.weights,
            )
        )

        return aggregate_score(
            scores,
        )

    def _meta_predict(
        self,
        inputs: DecisionInputs,
    ) -> TradingSignal:
        """
        Generate recommendation from
        trained meta-learning model.
        """

        features = (
            self.build_feature_vector(
                inputs,
            )
        )

        prediction = int(
            self.meta_classifier.predict(
                features,
            )[0]
        )

        mapping = {
            0: TradingSignal.SELL,
            1: TradingSignal.HOLD,
            2: TradingSignal.BUY,
        }

        return mapping.get(
            prediction,
            TradingSignal.HOLD,
        )
