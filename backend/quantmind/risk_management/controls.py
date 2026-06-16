from __future__ import annotations

import math


def maximum_exposure_check(
    current_exposure_pct: float,
    proposed_allocation_pct: float,
    maximum_exposure_pct: float = 0.25,
) -> bool:
    """
    Verify whether adding a new position
    violates exposure limits.

    Returns:
        True if allocation is allowed.
    """

    if (
        current_exposure_pct < 0
        or proposed_allocation_pct < 0
        or maximum_exposure_pct <= 0
    ):
        raise ValueError(
            "Exposure percentages "
            "must be valid."
        )

    return (
        current_exposure_pct
        + proposed_allocation_pct
        <= maximum_exposure_pct
    )


def recommend_stop_loss(
    entry_price: float,
    stop_loss_pct: float = 0.05,
) -> float:
    """
    Calculate stop-loss price.
    """

    if entry_price <= 0:
        raise ValueError(
            "Entry price must "
            "be positive."
        )

    if not (
        0 < stop_loss_pct < 1
    ):
        raise ValueError(
            "Invalid stop loss."
        )

    return round(
        entry_price
        * (1 - stop_loss_pct),
        2,
    )


def volatility_adjusted_allocation(
    annualized_volatility: float,
    base_allocation_pct: float = 0.10,
    target_volatility: float = 0.20,
) -> float:
    """
    Reduce allocations as volatility
    increases.
    """

    if annualized_volatility < 0:
        raise ValueError(
            "Volatility cannot "
            "be negative."
        )

    if (
        base_allocation_pct <= 0
        or target_volatility <= 0
    ):
        raise ValueError(
            "Allocation parameters "
            "must be positive."
        )

    adjustment_factor = (
        target_volatility
        / max(
            annualized_volatility,
            0.01,
        )
    )

    allocation = (
        base_allocation_pct
        * min(
            adjustment_factor,
            2.0,
        )
    )

    return round(
        allocation,
        4,
    )


def drawdown(
    portfolio_values,
) -> float:
    """
    Compute maximum drawdown.
    """

    if not portfolio_values:
        raise ValueError(
            "Portfolio history "
            "cannot be empty."
        )

    peak = portfolio_values[
        0
    ]

    maximum_drawdown = 0.0

    for value in (
        portfolio_values
    ):

        peak = max(
            peak,
            value,
        )

        current_drawdown = (
            peak - value
        ) / peak

        maximum_drawdown = max(
            maximum_drawdown,
            current_drawdown,
        )

    return round(
        maximum_drawdown,
        4,
    )


def drawdown_control(
    portfolio_values,
    maximum_allowed_drawdown: float = 0.20,
) -> bool:
    """
    Check whether drawdown limits
    have been breached.

    Returns:
        True if portfolio remains
        within limits.
    """

    current_drawdown = (
        drawdown(
            portfolio_values,
        )
    )

    return (
        current_drawdown
        <= maximum_allowed_drawdown
    )


def kelly_fraction(
    win_probability: float,
    win_loss_ratio: float,
) -> float:
    """
    Kelly Criterion allocation.

    f = p - (1-p)/b
    """

    if not (
        0 <= win_probability <= 1
    ):
        raise ValueError(
            "Invalid probability."
        )

    if win_loss_ratio <= 0:
        raise ValueError(
            "Invalid ratio."
        )

    fraction = (
        win_probability
        - (
            (
                1
                - win_probability
            )
            / win_loss_ratio
        )
    )

    return round(
        max(
            fraction,
            0.0,
        ),
        4,
    )
