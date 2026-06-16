from __future__ import annotations

from quantmind.domain.enums import (
    Outlook,
)


def inflation_outlook(
    inflation_rate: float,
) -> Outlook:
    """
    Moderate inflation is generally
    considered healthier for markets.
    """

    if inflation_rate < 2:
        return Outlook.NEUTRAL

    if inflation_rate <= 4:
        return Outlook.BULLISH

    return Outlook.BEARISH


def interest_rate_outlook(
    interest_rate: float,
) -> Outlook:
    """
    Lower rates generally support
    equity valuations.
    """

    if interest_rate <= 3:
        return Outlook.BULLISH

    if interest_rate <= 5:
        return Outlook.NEUTRAL

    return Outlook.BEARISH


def gdp_outlook(
    gdp_growth: float,
) -> Outlook:

    if gdp_growth >= 3:
        return Outlook.BULLISH

    if gdp_growth >= 1:
        return Outlook.NEUTRAL

    return Outlook.BEARISH


def unemployment_outlook(
    unemployment_rate: float,
) -> Outlook:

    if unemployment_rate <= 4:
        return Outlook.BULLISH

    if unemployment_rate <= 6:
        return Outlook.NEUTRAL

    return Outlook.BEARISH


def commodity_outlook(
    commodity_change_pct: float,
) -> Outlook:
    """
    Extremely high commodity inflation
    can pressure corporate margins.
    """

    if commodity_change_pct < -10:
        return Outlook.BEARISH

    if commodity_change_pct <= 10:
        return Outlook.NEUTRAL

    return Outlook.BEARISH


def currency_outlook(
    currency_strength_index: float,
) -> Outlook:
    """
    Simplified currency interpretation.
    """

    if currency_strength_index >= 60:
        return Outlook.BULLISH

    if currency_strength_index >= 40:
        return Outlook.NEUTRAL

    return Outlook.BEARISH
