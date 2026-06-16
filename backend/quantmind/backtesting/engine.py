from __future__ import annotations

from datetime import datetime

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

from quantmind.backtesting.portfolio import (
    Portfolio,
)

from quantmind.backtesting.schemas import (
    BacktestConfiguration,
    BacktestResult,
    PerformanceMetrics,
)

from quantmind.domain.enums import (
    TradingSignal,
)


class BacktestEngine:
    """
    Historical simulation engine.

    Responsibilities:
    - Execute strategy signals
    - Track portfolio state
    - Apply transaction costs
    - Apply slippage assumptions
    - Compute performance metrics
    """

    def __init__(
        self,
        configuration: (
            BacktestConfiguration
            | None
        ) = None,
    ) -> None:

        self.configuration = (
            configuration
            if configuration is not None
            else BacktestConfiguration()
        )

    def run(
        self,
        market_data: pd.DataFrame,
        signals: pd.Series,
        symbol: str = "ASSET",
        benchmark_returns: (
            pd.Series | None
        ) = None,
        position_size: int = 100,
    ) -> BacktestResult:
        """
        Run a historical simulation.

        market_data must contain:
            close

        signals:
            BUY / SELL / HOLD
        """

        if market_data.empty:
            raise ValueError(
                "Market data cannot "
                "be empty."
            )

        if len(market_data) != len(
            signals,
        ):
            raise ValueError(
                "Signals length must "
                "match market data."
            )

        portfolio = Portfolio(
            self.configuration,
        )

        equity_values = []

        for (
            timestamp,
            row,
        ), signal in zip(
            market_data.iterrows(),
            signals,
        ):

            if not isinstance(
                timestamp,
                datetime,
            ):

                timestamp = (
                    pd.Timestamp(
                        timestamp,
                    )
                    .to_pydatetime()
                )

            close_price = float(
                row["close"],
            )

            market_prices = {
                symbol: close_price,
            }

            if (
                signal
                == TradingSignal.BUY
                or signal == "BUY"
            ):

                try:

                    portfolio.execute_buy(
                        timestamp=timestamp,
                        symbol=symbol,
                        quantity=(
                            position_size
                        ),
                        price=(
                            close_price
                        ),
                    )

                except ValueError:
                    pass

            elif (
                signal
                == TradingSignal.SELL
                or signal == "SELL"
            ):

                quantity = (
                    portfolio
                    .position_quantity(
                        symbol,
                    )
                )

                if quantity > 0:

                    portfolio.execute_sell(
                        timestamp=timestamp,
                        symbol=symbol,
                        quantity=(
                            quantity
                        ),
                        price=(
                            close_price
                        ),
                    )

            snapshot = (
                portfolio.snapshot(
                    timestamp,
                    market_prices,
                )
            )

            equity_values.append(
                snapshot.total_equity,
            )

        equity_curve = pd.Series(
            equity_values,
            index=market_data.index,
        )

        returns = (
            equity_curve
            .pct_change()
            .dropna()
        )

        if benchmark_returns is None:

            benchmark_returns = (
                market_data[
                    "close"
                ]
                .pct_change()
                .dropna()
            )

        else:

            benchmark_returns = (
                benchmark_returns
                .iloc[
                    : len(returns)
                ]
                .reset_index(
                    drop=True,
                )
            )

        returns = returns.reset_index(
            drop=True,
        )

        metrics = (
            PerformanceMetrics(
                sharpe_ratio=round(
                    sharpe_ratio(
                        returns,
                    ),
                    4,
                ),
                sortino_ratio=round(
                    sortino_ratio(
                        returns,
                    ),
                    4,
                ),
                maximum_drawdown=round(
                    maximum_drawdown(
                        equity_curve,
                    ),
                    4,
                ),
                cagr=round(
                    cagr(
                        equity_curve,
                    ),
                    4,
                ),
                win_rate=round(
                    win_rate(
                        returns,
                    ),
                    4,
                ),
                volatility=round(
                    annualized_volatility(
                        returns,
                    ),
                    4,
                ),
                alpha=round(
                    alpha(
                        returns,
                        benchmark_returns,
                    ),
                    4,
                ),
                beta=round(
                    beta(
                        returns,
                        benchmark_returns,
                    ),
                    4,
                ),
            )
        )

        initial = (
            self.configuration
            .initial_capital
        )

        final = (
            equity_curve.iloc[-1]
        )

        total_return = (
            final - initial
        ) / initial

        return BacktestResult(
            trades=portfolio.trades,
            portfolio_history=(
                portfolio.snapshots
            ),
            metrics=metrics,
            total_return=round(
                total_return,
                4,
            ),
        )
