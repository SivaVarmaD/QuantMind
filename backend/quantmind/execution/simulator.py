from __future__ import annotations

from datetime import datetime

from quantmind.execution.matching import (
    MatchingEngine,
)

from quantmind.execution.orders import (
    OrderManager,
)

from quantmind.execution.portfolio import (
    ExecutionPortfolio,
)

from quantmind.execution.schemas import (
    Execution,
    Order,
    OrderStatus,
    SimulationResult,
)


class ExecutionSimulator:
    """
    Institutional-style execution simulator.

    Responsibilities:
    - Order submission
    - Order lifecycle management
    - Order matching
    - Portfolio updates
    - Account state tracking

    This simulator does NOT connect to
    real broker APIs.
    """

    def __init__(
        self,
        initial_cash: float = 100_000.0,
        commission_pct: float = 0.001,
    ) -> None:

        self.order_manager = (
            OrderManager()
        )

        self.matching_engine = (
            MatchingEngine(
                commission_pct=(
                    commission_pct
                )
            )
        )

        self.portfolio = (
            ExecutionPortfolio(
                initial_cash=(
                    initial_cash
                )
            )
        )

        self.executions: list[
            Execution
        ] = []

    def submit_order(
        self,
        order: Order,
    ) -> Order:
        """
        Submit an order into the
        execution simulator.
        """

        return (
            self.order_manager.submit(
                order,
            )
        )

    def process_market_update(
        self,
        symbol: str,
        market_price: float,
        timestamp: (
            datetime | None
        ) = None,
    ) -> list[Execution]:
        """
        Process a market update and
        attempt to fill pending orders.

        Returns:
            List of executions generated
            by the update.
        """

        timestamp = (
            timestamp
            or datetime.utcnow()
        )

        executions = []

        pending_orders = (
            self.order_manager
            .pending_orders()
        )

        for order in (
            pending_orders
        ):

            if (
                order.symbol
                != symbol
            ):
                continue

            try:

                execution = (
                    self.matching_engine
                    .match(
                        order=order,
                        market_price=(
                            market_price
                        ),
                        timestamp=(
                            timestamp
                        ),
                    )
                )

                if execution is None:
                    continue

                self.portfolio.apply_execution(
                    execution,
                )

                self.order_manager.mark_filled(
                    order.order_id,
                )

                self.executions.append(
                    execution,
                )

                executions.append(
                    execution,
                )

            except ValueError:

                self.order_manager.reject(
                    order.order_id,
                )

        return executions

    def cancel_order(
        self,
        order_id: str,
    ) -> Order:
        """
        Cancel an order.
        """

        return (
            self.order_manager.cancel(
                order_id,
            )
        )

    def account_summary(
        self,
        market_prices: dict[
            str,
            float,
        ] | None = None,
    ) -> dict:
        """
        Return a snapshot of the
        current account state.
        """

        state = (
            self.portfolio.state(
                market_prices,
            )
        )

        return {
            "cash": state.cash,
            "market_value": (
                state.total_market_value
            ),
            "equity": (
                state.total_equity
            ),
            "positions": (
                len(
                    state.positions
                )
            ),
            "executions": len(
                self.executions,
            ),
        }

    def simulation_result(
        self,
        market_prices: dict[
            str,
            float,
        ] | None = None,
    ) -> SimulationResult:
        """
        Return the complete simulation
        result.
        """

        state = (
            self.portfolio.state(
                market_prices,
            )
        )

        rejected_orders = sum(
            1
            for order in (
                self.order_manager
                .orders.values()
            )
            if (
                order.status
                == OrderStatus.REJECTED
            )
        )

        return SimulationResult(
            executions=(
                self.executions
            ),
            account_state=state,
            filled_orders=len(
                self.executions,
            ),
            rejected_orders=(
                rejected_orders
            ),
        )

    def reset(
        self,
        initial_cash: float = 100_000.0,
    ) -> None:
        """
        Reset simulator state.
        """

        self.order_manager = (
            OrderManager()
        )

        self.portfolio = (
            ExecutionPortfolio(
                initial_cash=(
                    initial_cash
                )
            )
        )

        self.executions.clear()

    def health_check(
        self,
    ) -> dict:
        """
        Health information for the
        execution subsystem.
        """

        return {
            "component": (
                "execution_simulator"
            ),
            "status": "healthy",
            "orders": len(
                self.order_manager
                .orders
            ),
            "executions": len(
                self.executions,
            ),
        }
