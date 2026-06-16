from __future__ import annotations

from quantmind.execution.schemas import (
    AccountState,
    Execution,
    OrderSide,
    Position,
)


class ExecutionPortfolio:
    """
    Portfolio accounting engine used by the
    execution simulator.

    Responsibilities:
    - Cash tracking
    - Position management
    - Average price calculations
    - Equity calculations
    """

    def __init__(
        self,
        initial_cash: float = 100_000.0,
    ) -> None:

        if initial_cash < 0:
            raise ValueError(
                "Initial cash must be "
                "non-negative."
            )

        self.cash = initial_cash

        self.positions: dict[
            str,
            Position,
        ] = {}

    def apply_execution(
        self,
        execution: Execution,
    ) -> None:
        """
        Update portfolio state after
        an execution.
        """

        symbol = execution.symbol

        if (
            symbol
            not in self.positions
        ):
            self.positions[
                symbol
            ] = Position(
                symbol=symbol,
            )

        position = (
            self.positions[
                symbol
            ]
        )

        total_cost = (
            execution.quantity
            * execution.execution_price
            + execution.commission
        )

        if (
            execution.side
            == OrderSide.BUY
        ):

            if total_cost > self.cash:
                raise ValueError(
                    "Insufficient cash "
                    "for execution."
                )

            previous_quantity = (
                position.quantity
            )

            new_quantity = (
                previous_quantity
                + execution.quantity
            )

            if new_quantity > 0:

                position.average_price = (
                    (
                        position.average_price
                        * previous_quantity
                    )
                    + (
                        execution.execution_price
                        * execution.quantity
                    )
                ) / new_quantity

            position.quantity = (
                new_quantity
            )

            self.cash -= total_cost

        else:

            if (
                position.quantity
                < execution.quantity
            ):
                raise ValueError(
                    "Insufficient "
                    "holdings."
                )

            proceeds = (
                execution.quantity
                * execution.execution_price
                - execution.commission
            )

            position.quantity -= (
                execution.quantity
            )

            self.cash += proceeds

            if (
                position.quantity
                == 0
            ):
                position.average_price = (
                    0.0
                )

    def market_value(
        self,
        market_prices: dict[
            str,
            float,
        ],
    ) -> float:
        """
        Compute current market value of
        all positions.
        """

        total = 0.0

        for (
            symbol,
            position,
        ) in (
            self.positions.items()
        ):

            price = market_prices.get(
                symbol,
                0.0,
            )

            total += (
                position.quantity
                * price
            )

        return round(
            total,
            2,
        )

    def total_equity(
        self,
        market_prices: dict[
            str,
            float,
        ],
    ) -> float:
        """
        Compute total account equity.
        """

        return round(
            self.cash
            + self.market_value(
                market_prices,
            ),
            2,
        )

    def state(
        self,
        market_prices: dict[
            str,
            float,
        ] | None = None,
    ) -> AccountState:
        """
        Return current account state.
        """

        market_prices = (
            market_prices
            or {}
        )

        market_value = (
            self.market_value(
                market_prices,
            )
        )

        equity = (
            self.cash
            + market_value
        )

        return AccountState(
            cash=round(
                self.cash,
                2,
            ),
            positions={
                symbol: Position(
                    symbol=(
                        position.symbol
                    ),
                    quantity=(
                        position.quantity
                    ),
                    average_price=(
                        round(
                            position.average_price,
                            4,
                        )
                    ),
                )
                for (
                    symbol,
                    position,
                ) in (
                    self.positions.items()
                )
            },
            total_market_value=(
                round(
                    market_value,
                    2,
                )
            ),
            total_equity=round(
                equity,
                2,
            ),
        )

    def has_position(
        self,
        symbol: str,
    ) -> bool:

        position = (
            self.positions.get(
                symbol,
            )
        )

        return (
            position is not None
            and position.quantity
            > 0
        )

    def position_quantity(
        self,
        symbol: str,
    ) -> int:

        position = (
            self.positions.get(
                symbol,
            )
        )

        if position is None:
            return 0

        return position.quantity
