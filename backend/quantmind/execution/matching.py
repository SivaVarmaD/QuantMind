from __future__ import annotations

from datetime import datetime

from quantmind.execution.schemas import (
    Execution,
    Order,
    OrderSide,
    OrderStatus,
    OrderType,
)


class MatchingEngine:
    """
    Simplified matching engine used by the
    execution simulator.

    Responsibilities:
    - Evaluate market orders
    - Evaluate limit orders
    - Evaluate stop orders
    - Generate executions
    """

    def __init__(
        self,
        commission_pct: float = 0.001,
    ) -> None:

        if commission_pct < 0:
            raise ValueError(
                "Commission cannot "
                "be negative."
            )

        self.commission_pct = (
            commission_pct
        )

    def match(
        self,
        order: Order,
        market_price: float,
        timestamp: (
            datetime | None
        ) = None,
    ) -> Execution | None:
        """
        Attempt to match an order.

        Returns:
            Execution if filled,
            otherwise None.
        """

        if market_price <= 0:
            raise ValueError(
                "Market price must "
                "be positive."
            )

        timestamp = (
            timestamp
            or datetime.utcnow()
        )

        execution_price = (
            self._execution_price(
                order,
                market_price,
            )
        )

        if execution_price is None:
            return None

        order.status = (
            OrderStatus.FILLED
        )

        commission = (
            execution_price
            * order.quantity
            * self.commission_pct
        )

        return Execution(
            order_id=order.order_id,
            symbol=order.symbol,
            side=order.side,
            quantity=order.quantity,
            execution_price=(
                round(
                    execution_price,
                    4,
                )
            ),
            executed_at=timestamp,
            commission=round(
                commission,
                4,
            ),
        )

    def _execution_price(
        self,
        order: Order,
        market_price: float,
    ) -> float | None:

        if (
            order.order_type
            == OrderType.MARKET
        ):

            return market_price

        if (
            order.order_type
            == OrderType.LIMIT
        ):

            return (
                self._limit_fill(
                    order,
                    market_price,
                )
            )

        if (
            order.order_type
            == OrderType.STOP
        ):

            return (
                self._stop_fill(
                    order,
                    market_price,
                )
            )

        return None

    @staticmethod
    def _limit_fill(
        order: Order,
        market_price: float,
    ) -> float | None:
        """
        Determine whether a limit order
        executes.
        """

        if (
            order.limit_price
            is None
        ):
            return None

        if (
            order.side
            == OrderSide.BUY
        ):

            if (
                market_price
                <= order.limit_price
            ):

                return market_price

        else:

            if (
                market_price
                >= order.limit_price
            ):

                return market_price

        return None

    @staticmethod
    def _stop_fill(
        order: Order,
        market_price: float,
    ) -> float | None:
        """
        Determine whether a stop order
        triggers.
        """

        if (
            order.stop_price
            is None
        ):
            return None

        if (
            order.side
            == OrderSide.BUY
        ):

            if (
                market_price
                >= order.stop_price
            ):

                return market_price

        else:

            if (
                market_price
                <= order.stop_price
            ):

                return market_price

        return None
