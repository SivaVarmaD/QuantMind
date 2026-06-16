import numpy as np
import pandas as pd

from quantmind.backtesting.metrics import (
    alpha,
    annualized_volatility,
    beta,
    cagr,
    maximum_drawdown,
    sharpe_ratio,
    sortino_ratio,
    win_rate,
)


def sample_returns():

    np.random.seed(
        42,
    )

    return pd.Series(
        np.random.normal(
            0.001,
            0.02,
            252,
        )
    )


def test_sharpe():

    result = sharpe_ratio(
        sample_returns(),
    )

    assert isinstance(
        result,
        float,
    )


def test_sortino():

    result = sortino_ratio(
        sample_returns(),
    )

    assert isinstance(
        result,
        float,
    )


def test_drawdown():

    curve = pd.Series(
        [
            100,
            120,
            90,
            150,
        ]
    )

    result = (
        maximum_drawdown(
            curve,
        )
    )

    assert result == 0.25


def test_cagr():

    curve = pd.Series(
        np.linspace(
            100,
            150,
            504,
        )
    )

    result = cagr(
        curve,
    )

    assert result > 0


def test_win_rate():

    result = win_rate(
        sample_returns(),
    )

    assert (
        0
        <= result
        <= 1
    )


def test_volatility():

    result = (
        annualized_volatility(
            sample_returns(),
        )
    )

    assert result > 0


def test_beta_alpha():

    returns = (
        sample_returns()
    )

    benchmark = (
        sample_returns()
    )

    beta_value = beta(
        returns,
        benchmark,
    )

    alpha_value = alpha(
        returns,
        benchmark,
    )

    assert isinstance(
        beta_value,
        float,
    )

    assert isinstance(
        alpha_value,
        float,
    )
