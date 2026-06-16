from __future__ import annotations

import numpy as np
import pandas as pd

from quantmind.backtesting.engine import (
    BacktestEngine,
)

from quantmind.backtesting.schemas import (
    BacktestConfiguration,
)

from quantmind.domain.enums import (
    TradingSignal,
)


def create_market_data(
    periods: int = 252,
) -> pd.DataFrame:

    np.random.seed(
        42,
    )

    returns = np.random.normal(
        loc=0.0005,
        scale=0.015,
        size=periods,
    )

    prices = [100.0]

    for value in returns:

        prices.append(
            prices[-1]
            * (1 + value)
        )

    prices = prices[:-1]

    index = pd.date_range(
        start="2024-01-01",
        periods=periods,
        freq="D",
    )

    return pd.DataFrame(
        {
            "close": prices,
        },
        index=index,
    )


def create_signals(
    periods: int = 252,
) -> pd.Series:

    signals = []

    for index in range(
        periods,
    ):

        if index % 40 == 0:

            signals.append(
                TradingSignal.BUY,
            )

        elif index % 40 == 20:

            signals.append(
                TradingSignal.SELL,
            )

        else:

            signals.append(
                TradingSignal.HOLD,
            )

    return pd.Series(
        signals,
    )


def test_backtest_runs():

    engine = BacktestEngine()

    result = engine.run(
        market_data=(
            create_market_data()
        ),
        signals=(
            create_signals()
        ),
    )

    assert (
        result is not None
    )

    assert (
        len(
            result.portfolio_history
        )
        > 0
    )


def test_metrics_generated():

    engine = BacktestEngine()

    result = engine.run(
        market_data=(
            create_market_data()
        ),
        signals=(
            create_signals()
        ),
    )

    metrics = result.metrics

    assert hasattr(
        metrics,
        "sharpe_ratio",
    )

    assert hasattr(
        metrics,
        "sortino_ratio",
    )

    assert hasattr(
        metrics,
        "maximum_drawdown",
    )

    assert hasattr(
        metrics,
        "cagr",
    )

    assert hasattr(
        metrics,
        "win_rate",
    )

    assert hasattr(
        metrics,
        "volatility",
    )

    assert hasattr(
        metrics,
        "alpha",
    )

    assert hasattr(
        metrics,
        "beta",
    )


def test_trade_execution():

    engine = BacktestEngine()

    result = engine.run(
        market_data=(
            create_market_data()
        ),
        signals=(
            create_signals()
        ),
    )

    assert (
        len(
            result.trades
        )
        > 0
    )

    trade = result.trades[
        0
    ]

    assert (
        trade.quantity
        > 0
    )

    assert (
        trade.price
        > 0
    )


def test_portfolio_history_length():

    market_data = (
        create_market_data()
    )

    engine = BacktestEngine()

    result = engine.run(
        market_data=market_data,
        signals=(
            create_signals(
                len(
                    market_data
                )
            )
        ),
    )

    assert (
        len(
            result.portfolio_history
        )
        == len(
            market_data
        )
    )


def test_total_return_type():

    engine = BacktestEngine()

    result = engine.run(
        market_data=(
            create_market_data()
        ),
        signals=(
            create_signals()
        ),
    )

    assert isinstance(
        result.total_return,
        float,
    )


def test_configuration_respected():

    configuration = (
        BacktestConfiguration(
            initial_capital=50_000,
            transaction_cost_pct=0.002,
            slippage_pct=0.001,
        )
    )

    engine = BacktestEngine(
        configuration=(
            configuration
        )
    )

    result = engine.run(
        market_data=(
            create_market_data()
        ),
        signals=(
            create_signals()
        ),
    )

    first_snapshot = (
        result.portfolio_history[
            0
        ]
    )

    assert (
        first_snapshot.cash
        <= configuration
        .initial_capital
    )


def test_signal_length_validation():

    engine = BacktestEngine()

    market_data = (
        create_market_data()
    )

    signals = pd.Series(
        [
            TradingSignal.BUY,
            TradingSignal.SELL,
        ]
    )

    try:

        engine.run(
            market_data=market_data,
            signals=signals,
        )

        assert False

    except ValueError as exc:

        assert (
            "Signals length"
            in str(exc)
        )


def test_empty_market_data():

    engine = BacktestEngine()

    try:

        engine.run(
            market_data=(
                pd.DataFrame()
            ),
            signals=(
                pd.Series(
                    dtype=object,
                )
            ),
        )

        assert False

    except ValueError as exc:

        assert (
            "Market data"
            in str(exc)
        )
