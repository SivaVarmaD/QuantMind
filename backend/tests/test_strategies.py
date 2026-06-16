import numpy as np
import pandas as pd
import pytest

from quantmind.agents.technical.strategies import (
    calculate_strategy_returns,
    generate_strategy_result,
    run_strategy_backtest,
    signal_to_position,
)
from quantmind.domain.enums import (
    TradingSignal,
)


@pytest.fixture
def strategy_data():

    periods = 120

    close = np.linspace(
        100,
        150,
        periods,
    )

    return pd.DataFrame(
        {
            "open": close - 1,
            "high": close + 2,
            "low": close - 2,
            "close": close,
            "volume": np.full(
                periods,
                10000,
            ),
        }
    )


def test_generate_strategy_result(
    strategy_data,
):

    result = (
        generate_strategy_result(
            strategy_data,
        )
    )

    assert (
        result.signal
        in TradingSignal
    )

    assert (
        0.0
        <= result.confidence
        <= 1.0
    )


def test_backtest_generation(
    strategy_data,
):

    results = (
        run_strategy_backtest(
            strategy_data,
        )
    )

    assert (
        len(results)
        > 0
    )

    assert (
        "signal"
        in results.columns
    )


def test_position_mapping():

    assert (
        signal_to_position(
            TradingSignal.BUY,
        )
        == 1
    )

    assert (
        signal_to_position(
            TradingSignal.SELL,
        )
        == -1
    )

    assert (
        signal_to_position(
            TradingSignal.HOLD,
        )
        == 0
    )


def test_strategy_returns(
    strategy_data,
):

    backtest = (
        run_strategy_backtest(
            strategy_data,
        )
    )

    results = (
        calculate_strategy_returns(
            backtest,
        )
    )

    assert (
        "strategy_return"
        in results.columns
    )

    assert (
        "cumulative_return"
        in results.columns
    )


def test_empty_returns():

    with pytest.raises(
        ValueError,
    ):

        calculate_strategy_returns(
            pd.DataFrame(),
        )
