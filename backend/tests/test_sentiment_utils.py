from quantmind.agents.sentiment.utils import (
    lexicon_sentiment,
)
from quantmind.domain.enums import (
    SentimentLabel,
)


def test_positive_sentiment():

    sentiment, confidence = (
        lexicon_sentiment(
            (
                "The company reported "
                "strong growth and "
                "record profits."
            )
        )
    )

    assert (
        sentiment
        ==
        SentimentLabel.POSITIVE
    )

    assert (
        confidence > 0.5
    )


def test_negative_sentiment():

    sentiment, confidence = (
        lexicon_sentiment(
            (
                "The company missed "
                "expectations and "
                "reported a loss."
            )
        )
    )

    assert (
        sentiment
        ==
        SentimentLabel.NEGATIVE
    )

    assert (
        confidence > 0.5
    )


def test_neutral_sentiment():

    sentiment, confidence = (
        lexicon_sentiment(
            "The board meeting "
            "was conducted today."
        )
    )

    assert (
        sentiment
        ==
        SentimentLabel.NEUTRAL
    )

    assert (
        confidence == 0.50
    )
