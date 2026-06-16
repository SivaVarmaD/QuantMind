from quantmind.agents.macro.indicators import (
    commodity_outlook,
    currency_outlook,
    gdp_outlook,
    inflation_outlook,
    interest_rate_outlook,
    unemployment_outlook,
)

from quantmind.domain.enums import (
    Outlook,
)


def test_inflation_outlook():

    assert (
        inflation_outlook(3)
        ==
        Outlook.BULLISH
    )

    assert (
        inflation_outlook(7)
        ==
        Outlook.BEARISH
    )


def test_interest_rate_outlook():

    assert (
        interest_rate_outlook(2)
        ==
        Outlook.BULLISH
    )

    assert (
        interest_rate_outlook(6)
        ==
        Outlook.BEARISH
    )


def test_gdp_outlook():

    assert (
        gdp_outlook(4)
        ==
        Outlook.BULLISH
    )

    assert (
        gdp_outlook(0)
        ==
        Outlook.BEARISH
    )


def test_unemployment_outlook():

    assert (
        unemployment_outlook(3)
        ==
        Outlook.BULLISH
    )

    assert (
        unemployment_outlook(8)
        ==
        Outlook.BEARISH
    )


def test_currency_outlook():

    assert (
        currency_outlook(70)
        ==
        Outlook.BULLISH
    )

    assert (
        currency_outlook(20)
        ==
        Outlook.BEARISH
    )


def test_commodity_outlook():

    assert (
        commodity_outlook(5)
        ==
        Outlook.NEUTRAL
    )
