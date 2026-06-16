from __future__ import annotations

from collections import Counter

from quantmind.backtesting.schemas import (
    BacktestResult,
    Trade,
)


class BacktestReportGenerator:
    """
    Generate explainable reports from
    backtesting results.
    """

    def generate_summary(
        self,
        result: BacktestResult,
    ) -> dict:

        metrics = result.metrics

        return {
            "total_return": (
                result.total_return
            ),
            "number_of_trades": len(
                result.trades,
            ),
            "sharpe_ratio": (
                metrics.sharpe_ratio
            ),
            "sortino_ratio": (
                metrics.sortino_ratio
            ),
            "maximum_drawdown": (
                metrics.maximum_drawdown
            ),
            "cagr": metrics.cagr,
            "win_rate": (
                metrics.win_rate
            ),
            "volatility": (
                metrics.volatility
            ),
            "alpha": metrics.alpha,
            "beta": metrics.beta,
        }

    def generate_trade_analysis(
        self,
        result: BacktestResult,
    ) -> dict:

        buy_trades = [
            trade
            for trade in result.trades
            if trade.side == "BUY"
        ]

        sell_trades = [
            trade
            for trade in result.trades
            if trade.side == "SELL"
        ]

        transaction_costs = sum(
            trade.transaction_cost
            for trade in result.trades
        )

        slippage_costs = sum(
            trade.slippage_cost
            for trade in result.trades
        )

        return {
            "buy_trades": len(
                buy_trades,
            ),
            "sell_trades": len(
                sell_trades,
            ),
            "transaction_costs": round(
                transaction_costs,
                2,
            ),
            "slippage_costs": round(
                slippage_costs,
                2,
            ),
        }

    def generate_equity_analysis(
        self,
        result: BacktestResult,
    ) -> dict:

        if (
            not result.portfolio_history
        ):
            return {
                "starting_equity": 0,
                "ending_equity": 0,
                "peak_equity": 0,
            }

        equities = [
            snapshot.total_equity
            for snapshot in (
                result.portfolio_history
            )
        ]

        return {
            "starting_equity": equities[
                0
            ],
            "ending_equity": equities[
                -1
            ],
            "peak_equity": max(
                equities,
            ),
        }

    def generate_activity_analysis(
        self,
        result: BacktestResult,
    ) -> dict:

        monthly_activity = (
            Counter()
        )

        for trade in (
            result.trades
        ):

            month = (
                trade.timestamp.strftime(
                    "%Y-%m"
                )
            )

            monthly_activity[
                month
            ] += 1

        return {
            "monthly_activity": dict(
                monthly_activity,
            ),
        }

    def generate_full_report(
        self,
        result: BacktestResult,
    ) -> dict:

        return {
            "summary": (
                self.generate_summary(
                    result,
                )
            ),
            "trades": (
                self.generate_trade_analysis(
                    result,
                )
            ),
            "equity": (
                self.generate_equity_analysis(
                    result,
                )
            ),
            "activity": (
                self.generate_activity_analysis(
                    result,
                )
            ),
        }

    def narrative(
        self,
        result: BacktestResult,
    ) -> str:

        metrics = result.metrics

        return (
            f"The strategy generated "
            f"a total return of "
            f"{result.total_return:.2%} "
            f"with a Sharpe ratio of "
            f"{metrics.sharpe_ratio:.2f}. "
            f"Maximum drawdown was "
            f"{metrics.maximum_drawdown:.2%}, "
            f"while annualized volatility "
            f"measured "
            f"{metrics.volatility:.2%}. "
            f"The strategy executed "
            f"{len(result.trades)} trades."
        )
