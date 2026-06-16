from __future__ import annotations

import numpy as np
import pandas as pd


TRADING_DAYS = 252


def sharpe_ratio(
    returns: pd.Series,
    risk_free_rate: float = 0.02,
) -> float:

    excess_returns = (
        returns
        - risk_free_rate
        / TRADING_DAYS
    )

    std = excess_returns.std()

    if std == 0:
        return 0.0

    return float(
        np.sqrt(TRADING_DAYS)
        * excess_returns.mean()
        / std
    )


def sortino_ratio(
    returns: pd.Series,
    risk_free_rate: float = 0.02,
) -> float:

    excess_returns = (
        returns
        - risk_free_rate
        / TRADING_DAYS
    )

    downside = excess_returns[
        excess_returns < 0
    ]

    downside_std = (
        downside.std()
    )

    if (
        downside_std == 0
        or np.isnan(
            downside_std
        )
    ):
        return 0.0

    return float(
        np.sqrt(TRADING_DAYS)
        * excess_returns.mean()
        / downside_std
    )


def maximum_drawdown(
    equity_curve: pd.Series,
) -> float:

    running_max = (
        equity_curve.cummax()
    )

    drawdowns = (
        equity_curve
        - running_max
    ) / running_max

    return float(
        abs(
            drawdowns.min()
        )
    )


def cagr(
    equity_curve: pd.Series,
) -> float:

    if len(equity_curve) < 2:
        return 0.0

    years = (
        len(equity_curve)
        / TRADING_DAYS
    )

    initial = equity_curve.iloc[
        0
    ]

    final = equity_curve.iloc[
        -1
    ]

    if initial <= 0:
        return 0.0

    return float(
        (
            final / initial
        )
        ** (1 / years)
        - 1
    )


def win_rate(
    returns: pd.Series,
) -> float:

    if returns.empty:
        return 0.0

    wins = (
        returns > 0
    ).sum()

    return float(
        wins
        / len(returns)
    )


def annualized_volatility(
    returns: pd.Series,
) -> float:

    return float(
        returns.std()
        * np.sqrt(
            TRADING_DAYS
        )
    )


def beta(
    returns: pd.Series,
    benchmark_returns: pd.Series,
) -> float:

    covariance = np.cov(
        returns,
        benchmark_returns,
    )[0, 1]

    variance = (
        benchmark_returns.var()
    )

    if variance == 0:
        return 0.0

    return float(
        covariance
        / variance
    )


def alpha(
    returns: pd.Series,
    benchmark_returns: pd.Series,
    risk_free_rate: float = 0.02,
) -> float:

    strategy_return = (
        returns.mean()
        * TRADING_DAYS
    )

    benchmark_return = (
        benchmark_returns.mean()
        * TRADING_DAYS
    )

    beta_value = beta(
        returns,
        benchmark_returns,
    )

    return float(
        strategy_return
        - (
            risk_free_rate
            + beta_value
            * (
                benchmark_return
                - risk_free_rate
            )
        )
    )
