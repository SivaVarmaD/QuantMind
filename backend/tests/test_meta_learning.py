import numpy as np
import pytest

from quantmind.decision_engine.meta_learning import (
    MetaLearningClassifier,
)


def test_training():

    model = (
        MetaLearningClassifier()
    )

    features = np.random.rand(
        100,
        4,
    )

    labels = np.random.randint(
        0,
        3,
        100,
    )

    metrics = (
        model.train(
            features,
            labels,
        )
    )

    assert (
        "accuracy"
        in metrics
    )

    assert (
        model.is_trained
        is True
    )


def test_prediction():

    model = (
        MetaLearningClassifier()
    )

    features = np.random.rand(
        100,
        4,
    )

    labels = np.random.randint(
        0,
        3,
        100,
    )

    model.train(
        features,
        labels,
    )

    predictions = (
        model.predict(
            features[:5],
        )
    )

    assert (
        len(predictions)
        == 5
    )


def test_predict_before_training():

    model = (
        MetaLearningClassifier()
    )

    with pytest.raises(
        RuntimeError,
    ):

        model.predict(
            np.random.rand(
                2,
                4,
            )
        )
