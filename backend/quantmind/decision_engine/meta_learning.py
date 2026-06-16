from __future__ import annotations

import joblib
import numpy as np

from pathlib import Path

from sklearn.ensemble import (
    RandomForestClassifier,
)

from sklearn.metrics import (
    accuracy_score,
)

from sklearn.model_selection import (
    train_test_split,
)


class MetaLearningClassifier:
    """
    Meta-learning layer used for stacking
    ensemble outputs.

    This classifier learns how to combine
    outputs from individual agents into a
    final decision.
    """

    def __init__(
        self,
        random_state: int = 42,
    ) -> None:

        self.model = (
            RandomForestClassifier(
                n_estimators=100,
                max_depth=5,
                random_state=random_state,
            )
        )

        self.is_trained = False

    def train(
        self,
        features: np.ndarray,
        labels: np.ndarray,
        test_size: float = 0.2,
    ) -> dict[str, float]:
        """
        Train the meta-learning model.
        """

        if len(features) == 0:
            raise ValueError(
                "Training data cannot "
                "be empty."
            )

        (
            x_train,
            x_test,
            y_train,
            y_test,
        ) = train_test_split(
            features,
            labels,
            test_size=test_size,
            random_state=42,
            stratify=labels,
        )

        self.model.fit(
            x_train,
            y_train,
        )

        predictions = (
            self.model.predict(
                x_test,
            )
        )

        accuracy = (
            accuracy_score(
                y_test,
                predictions,
            )
        )

        self.is_trained = True

        return {
            "accuracy": round(
                accuracy,
                4,
            ),
        }

    def predict(
        self,
        features: np.ndarray,
    ) -> np.ndarray:
        """
        Predict final recommendations.
        """

        if not self.is_trained:
            raise RuntimeError(
                "Meta-learning model "
                "has not been trained."
            )

        return self.model.predict(
            features,
        )

    def predict_proba(
        self,
        features: np.ndarray,
    ) -> np.ndarray:
        """
        Return prediction probabilities.
        """

        if not self.is_trained:
            raise RuntimeError(
                "Meta-learning model "
                "has not been trained."
            )

        return (
            self.model.predict_proba(
                features,
            )
        )

    def save(
        self,
        path: str,
    ) -> None:
        """
        Persist trained model.
        """

        if not self.is_trained:
            raise RuntimeError(
                "Cannot save an "
                "untrained model."
            )

        Path(
            path,
        ).parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        joblib.dump(
            self.model,
            path,
        )

    def load(
        self,
        path: str,
    ) -> None:
        """
        Load persisted model.
        """

        self.model = (
            joblib.load(
                path,
            )
        )

        self.is_trained = True
