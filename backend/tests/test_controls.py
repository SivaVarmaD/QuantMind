import pytest

from quantmind.risk_management.controls import (
    drawdown,
    drawdown_control,
    kelly_fraction,
    maximum_exposure_check,
    recommend_stop_loss,
    volatility_adjusted_allocation,
)


def test_exposure_check():

    assert (
        maximum_exposure_check(
            0.10,
            0.10,
            0.25,
        )
        is True
    )

    assert (
        maximum_exposure_check(
            0.20,
            0.10,
            0.25,
        )
        is False
    )


def test_stop_loss():

    stop = (
        recommend_stop_loss(
            100,
            0.05,
        )
    )

    assert stop == 95.0


def test_volatility_allocation():

    allocation = (
        volatility_adjusted_allocation(
            annualized_volatility=0.40,
            base_allocation_pct=0.10,
        )
    )

    assert allocation < 0.10


def test_drawdown():

    result = drawdown(
        [
            100,
            120,
            110,
            90,
            95,
        ]
    )

    assert result == 0.25


def test_drawdown_control():

    assert (
        drawdown_control(
            [
                100,
                110,
                105,
            ]
        )
        is True
    )

    assert (
        drawdown_control(
            [
                100,
                120,
                90,
            ]
        )
        is False
    )


def test_kelly():

    result = (
        kelly_fraction(
            0.60,
            2.0,
        )
    )

    assert result == 0.4


def test_invalid_kelly():

    with pytest.raises(
        ValueError
    ):

        kelly_fraction(
            1.5,
            2,
        )
