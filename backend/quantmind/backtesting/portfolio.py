from __future__ import annotations

from collections import defaultdict
from datetime import datetime

from quantmind.backtesting.schemas import (
    BacktestConfiguration,
    PortfolioSnapshot,
    Trade,
)


class Portfolio:
    """
    Portfolio accounting engine used by
    the backtesting framework.

    Responsibilities:
    - Cash management
    - Position tracking
    - Trade recording
    - Equity computation
    - Transaction cost modeling
    - Slippage modeling
    """

    def __init__(
        self,
        configuration: BacktestConfiguration,
    ) -> None:

        self.configuration = (
            configuration
        )

        self.cash = (
            configuration.initial_capital
        )

        self.positions: dict[
            str,
            int,
        ] = defaultdict(int)

        self.trades: list[
            Trade
        ] = []

        self.snapshots: list[
            PortfolioSnapshot
        ] = []

    def execute_buy(
        self,
        timestamp: datetime,
        symbol: str,
        quantity: int,
        price: float,
    ) -> Trade:

        if quantity <= 0:
            raise ValueError(
                "Quantity must be positive."
            )

        transaction_cost = (
            quantity
            * price
            * self.configuration.transaction_cost_pct
        )

        slippage_cost = (
            quantity
            * price
            * self.configuration.slippage_pct
        )

        execution_price = (
            price
            * (
                1
                + self.configuration.slippage_pct
            )
        )

        total_cost = (
            quantity
            * execution_price
            + transaction_cost
            + slippage_cost
        )

        if total_cost > self.cash:
            raise ValueError(
                "Insufficient cash."
            )

        self.cash -= total_cost

        self.positions[
            symbol
        ] += quantity

        trade = Trade(
            timestamp=timestamp,
            symbol=symbol,
            side="BUY",
            quantity=quantity,
            price=execution_price,
            transaction_cost=(
                transaction_cost
            ),
            slippage_cost=(
                slippage_cost
            ),
        )

        self.trades.append(
            trade,
        )

        return trade

    def execute_sell(
        self,
        timestamp: datetime,
        symbol: str,
        quantity: int,
        price: float,
    ) -> Trade:

        if quantity <= 0:
            raise ValueError(
                "Quantity must be positive."
            )

        if (
            self.positions[symbol]
            < quantity
        ):
            raise ValueError(
                "Insufficient holdings."
            )

        transaction_cost = (
            quantity
            * price
            * self.configuration.transaction_cost_pct
        )

        slippage_cost = (
            quantity
            * price
            * self.configuration.slippage_pct
        )

        execution_price = (
            price
            * (
                1
                - self.configuration.slippage_pct
            )
        )

        proceeds = (
            quantity
            * execution_price
            - transaction_cost
            - slippage_cost
        )

        self.cash += proceeds

        self.positions[
            symbol
        ] -= quantity

        trade = Trade(
            timestamp=timestamp,
            symbol=symbol,
            side="SELL",
            quantity=quantity,
            price=execution_price,
            transaction_cost=(
                transaction_cost
            ),
            slippage_cost=(
                slippage_cost
            ),
        )

        self.trades.append(
            trade,
        )

        return trade

    def total_position_value(
        self,
        market_prices: dict[
            str,
            float,
        ],
    ) -> float:

        value = 0.0

        for (
            symbol,
            quantity,
        ) in self.positions.items():

            if quantity == 0:
                continue

            value += (
                quantity
                * market_prices.get(
                    symbol,
                    0.0,
                )
            )

        return round(
            value,
            2,
        )

    def total_equity(
        self,
        market_prices: dict[
            str,
            float,
        ],
    ) -> float:

        return round(
            self.cash
            + self.total_position_value(
                market_prices,
            ),
            2,
        )

    def snapshot(
        self,
        timestamp: datetime,
        market_prices: dict[
            str,
            float,
        ],
    ) -> PortfolioSnapshot:

        positions_value = (
            self.total_position_value(
                market_prices,
            )
        )

        equity = (
            self.cash
            + positions_value
        )

        snapshot = PortfolioSnapshot(
            timestamp=timestamp,
            cash=round(
                self.cash,
                2,
            ),
            positions_value=round(
                positions_value,
                2,
            ),
            total_equity=round(
                equity,
                2,
            ),
        )

        self.snapshots.append(
            snapshot,
        )

        return snapshot

    def position_quantity(
        self,
        symbol: str,
    ) -> int:

        return self.positions[
            symbol
        ]

    def has_position(
        self,
        symbol: str,
    ) -> bool:

        return (
            self.positions[symbol]
            > 0
        )

    def portfolio_state(
        self,
    ) -> dict:

        return {
            "cash": round(
                self.cash,
                2,
            ),
            "positions": dict(
                self.positions,
            ),
            "number_of_trades": len(
                self.trades,
            ),
        }
