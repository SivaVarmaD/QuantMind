import pandas as pd
import pytest

from quantmind.risk_management.diversification import (
    correlation_score,
    diversification_score,
    evaluate_diversification,
    herfindahl_hirschman_index,
    sector_concentration,
)


def test_hhi():

    hhi = (
        herfindahl_hirschman_index(
            [
                0.25,
                0.25,
                0.25,
                0.25,
            ],
        )
    )

    assert (
        round(hhi, 2)
        == 0.25
    )


def test_diversification_score():

    score = (
        diversification_score(
            [
                0.25,
                0.25,
                0.25,
                0.25,
            ],
        )
    )

    assert score == 75.0


def test_sector_concentration():

    result = (
        sector_concentration(
            [
                "Technology",
                "Healthcare",
                "Technology",
                "Energy",
            ],
        )
    )

    assert (
        result["Technology"]
        == 0.5
    )


def test_correlation_score():

    matrix = pd.DataFrame(
        [
            [1.0, 0.2, 0.3],
            [0.2, 1.0, 0.1],
            [0.3, 0.1, 1.0],
        ]
    )

    score = (
        correlation_score(
            matrix,
        )
    )

    assert (
        0
        <= score
        <= 100
    )


def test_evaluate_diversification():

    result = (
        evaluate_diversification(
            weights=[
                0.25,
                0.25,
                0.25,
                0.25,
            ],
            sectors=[
                "Technology",
                "Healthcare",
                "Energy",
                "Financials",
            ],
        )
    )

    assert (
        0
        <= result.diversification_score
        <= 100
    )

    assert (
        len(
            result.explanation,
        )
        > 0
    )


def test_empty_weights():

    with pytest.raises(
        ValueError,
    ):

        herfindahl_hirschman_index(
            [],
        )


def test_empty_sector_list():

    with pytest.raises(
        ValueError,
    ):

        sector_concentration(
            [],
        )


def test_empty_correlation_matrix():

    with pytest.raises(
        ValueError,
    ):

        correlation_score(
            pd.DataFrame(),
        )
