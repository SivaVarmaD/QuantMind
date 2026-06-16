from __future__ import annotations

from collections import Counter

import numpy as np
import pandas as pd

from quantmind.risk_management.schemas import (
    DiversificationResult,
)


def herfindahl_hirschman_index(
    weights: list[float],
) -> float:
    """
    Calculate the Herfindahl-Hirschman
    Index (HHI).

    Lower values indicate better
    diversification.

    HHI = Σ(w_i²)
    """

    if not weights:
        raise ValueError(
            "Weights cannot be empty."
        )

    total_weight = sum(
        weights,
    )

    if total_weight <= 0:
        raise ValueError(
            "Total weight must be positive."
        )

    normalized = [
        weight / total_weight
        for weight in weights
    ]

    return round(
        sum(
            weight**2
            for weight in normalized
        ),
        4,
    )


def diversification_score(
    weights: list[float],
) -> float:
    """
    Convert HHI into a diversification
    score between 0 and 100.
    """

    hhi = (
        herfindahl_hirschman_index(
            weights,
        )
    )

    score = (
        1 - hhi
    ) * 100

    return round(
        max(
            min(score, 100),
            0,
        ),
        2,
    )


def sector_concentration(
    sectors: list[str],
) -> dict[str, float]:
    """
    Compute sector allocation percentages.
    """

    if not sectors:
        raise ValueError(
            "Sector list cannot be empty."
        )

    counts = Counter(
        sectors,
    )

    total = len(
        sectors,
    )

    return {
        sector: round(
            count / total,
            4,
        )
        for (
            sector,
            count,
        ) in counts.items()
    }


def correlation_score(
    correlation_matrix: pd.DataFrame,
) -> float:
    """
    Compute a diversification score based
    on average pairwise correlations.

    Lower correlations imply better
    diversification.
    """

    if correlation_matrix.empty:
        raise ValueError(
            "Correlation matrix cannot be empty."
        )

    matrix = (
        correlation_matrix.values
    )

    mask = (
        ~np.eye(
            matrix.shape[0],
            dtype=bool,
        )
    )

    correlations = matrix[
        mask
    ]

    average_correlation = (
        np.mean(
            np.abs(
                correlations,
            )
        )
    )

    score = (
        1 - average_correlation
    ) * 100

    return round(
        max(
            min(score, 100),
            0,
        ),
        2,
    )


def evaluate_diversification(
    weights: list[float],
    sectors: list[str] | None = None,
) -> DiversificationResult:
    """
    Generate a diversification assessment.
    """

    score = (
        diversification_score(
            weights,
        )
    )

    if score >= 80:

        explanation = (
            "Portfolio exhibits "
            "strong diversification."
        )

    elif score >= 60:

        explanation = (
            "Portfolio diversification "
            "is moderate."
        )

    else:

        explanation = (
            "Portfolio appears "
            "concentrated."
        )

    if sectors:

        concentration = (
            sector_concentration(
                sectors,
            )
        )

        dominant = max(
            concentration,
            key=concentration.get,
        )

        explanation += (
            f" Largest sector exposure: "
            f"{dominant} "
            f"({concentration[dominant]:.0%})."
        )

    return DiversificationResult(
        diversification_score=score,
        explanation=explanation,
    )
