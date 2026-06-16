from __future__ import annotations

import math

import numpy as np
import pandas as pd

from quantmind.risk_management.schemas import (
    VaRResult,
)


CONFIDENCE_Z_SCORES = {
    0.90: 1.2816,
    0.95: 1.6449,
    0.99: 2.3263,
}


def historical_var(
    returns: pd.Series,
    confidence_level: float = 0.95,
    portfolio_value: float = 1.0,
) -> VaRResult:
    """
    Compute Historical Value-at-Risk (VaR).

    VaR represents the estimated maximum
    expected loss over a given period at
    a specified confidence level.

    Args:
        returns:
            Historical return series.

        confidence_level:
            Confidence level (e.g. 0.95).

        portfolio_value:
            Portfolio value used to scale
            VaR into monetary terms.

    Returns:
        VaRResult
    """

    if returns.empty:
        raise ValueError(
            "Returns series cannot be empty."
        )

    if not (
        0 < confidence_level < 1
    ):
        raise ValueError(
            "Confidence level must "
            "be between 0 and 1."
        )

    percentile = (
        (1 - confidence_level)
        * 100
    )

    var_return = abs(
        np.percentile(
            returns,
            percentile,
        )
    )

    var_value = (
        portfolio_value
        * var_return
    )

    return VaRResult(
        value_at_risk=round(
            float(var_value),
            2,
        ),
        confidence_level=(
            confidence_level
        ),
        holding_period_days=1,
    )


def parametric_var(
    returns: pd.Series,
    confidence_level: float = 0.95,
    portfolio_value: float = 1.0,
    holding_period_days: int = 1,
) -> VaRResult:
    """
    Compute variance-covariance
    (parametric) Value-at-Risk.

    Assumes normally distributed returns.
    """

    if returns.empty:
        raise ValueError(
            "Returns series cannot be empty."
        )

    if confidence_level not in (
        CONFIDENCE_Z_SCORES
    ):
        raise ValueError(
            "Unsupported confidence level."
        )

    mean_return = (
        returns.mean()
    )

    std_return = (
        returns.std()
    )

    z_score = (
        CONFIDENCE_Z_SCORES[
            confidence_level
        ]
    )

    var_return = (
        z_score
        * std_return
        - mean_return
    )

    var_return *= math.sqrt(
        holding_period_days
    )

    var_value = (
        portfolio_value
        * max(
            var_return,
            0,
        )
    )

    return VaRResult(
        value_at_risk=round(
            float(var_value),
            2,
        ),
        confidence_level=(
            confidence_level
        ),
        holding_period_days=(
            holding_period_days
        ),
    )


def expected_shortfall(
    returns: pd.Series,
    confidence_level: float = 0.95,
    portfolio_value: float = 1.0,
) -> float:
    """
    Compute Expected Shortfall (CVaR).

    Represents the average loss beyond
    the VaR threshold.
    """

    if returns.empty:
        raise ValueError(
            "Returns series cannot be empty."
        )

    threshold = np.percentile(
        returns,
        (
            1 - confidence_level
        )
        * 100,
    )

    tail_losses = returns[
        returns <= threshold
    ]

    if tail_losses.empty:
        return 0.0

    es = abs(
        tail_losses.mean()
    )

    return round(
        float(
            es
            * portfolio_value
        ),
        2,
    )
