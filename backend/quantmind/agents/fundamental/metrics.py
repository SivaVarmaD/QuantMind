from __future__ import annotations


def revenue_growth(
    current: float,
    previous: float,
) -> float:

    if previous == 0:
        return 0.0

    return (
        (
            current - previous
        )
        / previous
    ) * 100


def earnings_growth(
    current: float,
    previous: float,
) -> float:

    if previous == 0:
        return 0.0

    return (
        (
            current - previous
        )
        / abs(previous)
    ) * 100


def profit_margin(
    operating_income: float,
    revenue: float,
) -> float:

    if revenue == 0:
        return 0.0

    return (
        operating_income
        / revenue
    ) * 100


def free_cash_flow_margin(
    free_cash_flow: float,
    revenue: float,
) -> float:

    if revenue == 0:
        return 0.0

    return (
        free_cash_flow
        / revenue
    ) * 100


def debt_to_equity(
    total_debt: float,
    shareholders_equity: float,
) -> float:

    if shareholders_equity == 0:
        return float("inf")

    return (
        total_debt
        / shareholders_equity
    )


def return_on_equity(
    net_income: float,
    shareholders_equity: float,
) -> float:

    if shareholders_equity == 0:
        return 0.0

    return (
        net_income
        / shareholders_equity
    ) * 100


def pe_ratio(
    share_price: float,
    earnings_per_share: float,
) -> float:

    if earnings_per_share <= 0:
        return float("inf")

    return (
        share_price
        / earnings_per_share
    )
