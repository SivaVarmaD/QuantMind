import pytest

from quantmind.risk_management.position_sizing import (
    fixed_fractional_position_size,
)


def test_position_sizing():

    result = (
        fixed_fractional_position_size(
            portfolio_value=100000,
            asset_price=100,
            stop_loss_pct=0.05,
            risk_pct=0.02,
        )
    )

    assert (
        result.recommended_shares
        == 400
    )

    assert (
        result.capital_required
        == 40000
    )

    assert (
        result.risk_per_share
        == 5
    )


def test_invalid_portfolio():

    with pytest.raises(
        ValueError
    ):

        fixed_fractional_position_size(
            portfolio_value=0,
            asset_price=100,
            stop_loss_pct=0.05,
            risk_pct=0.02,
        )


def test_invalid_asset_price():

    with pytest.raises(
        ValueError
    ):

        fixed_fractional_position_size(
            portfolio_value=100000,
            asset_price=0,
            stop_loss_pct=0.05,
            risk_pct=0.02,
        )
