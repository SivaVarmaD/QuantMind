from __future__ import annotations

from quantmind.risk_management.schemas import (
    PositionSizingResult,
)


def fixed_fractional_position_size(
    portfolio_value: float,
    asset_price: float,
    stop_loss_pct: float,
    risk_pct: float,
) -> PositionSizingResult:
    """
    Fixed fractional position sizing.
    """

    if portfolio_value <= 0:
        raise ValueError(
            "Portfolio value must "
            "be positive."
        )

    if asset_price <= 0:
        raise ValueError(
            "Asset price must "
            "be positive."
        )

    risk_capital = (
        portfolio_value
        * risk_pct
    )

    risk_per_share = (
        asset_price
        * stop_loss_pct
    )

    if risk_per_share <= 0:

        recommended_shares = 0

    else:

        recommended_shares = int(
            risk_capital
            / risk_per_share
        )

    capital_required = (
        recommended_shares
        * asset_price
    )

    return PositionSizingResult(
        recommended_shares=(
            recommended_shares
        ),
        capital_required=round(
            capital_required,
            2,
        ),
        risk_per_share=round(
            risk_per_share,
            2,
        ),
    )
