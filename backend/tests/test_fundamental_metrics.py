from quantmind.agents.fundamental.metrics import (
    debt_to_equity,
    pe_ratio,
    return_on_equity,
    revenue_growth,
)


def test_revenue_growth():

    growth = revenue_growth(
        120,
        100,
    )

    assert growth == 20


def test_debt_to_equity():

    ratio = debt_to_equity(
        50,
        100,
    )

    assert ratio == 0.5


def test_roe():

    roe = return_on_equity(
        20,
        100,
    )

    assert roe == 20


def test_pe_ratio():

    pe = pe_ratio(
        100,
        5,
    )

    assert pe == 20
