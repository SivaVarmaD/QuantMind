from __future__ import annotations

from datetime import datetime
from uuid import uuid4

from quantmind.execution.schemas import (
    Order,
    OrderSide,
    OrderStatus,
    OrderType,
)


class OrderValidationError(
    ValueError,
):
    """
    Raised when an invalid order
    is submitted.
    """


class OrderFactory:
    """
    Factory responsible for creating
    validated order instances.
    """

    @staticmethod
    def market_order(
        symbol: str,
        side: OrderSide,
        quantity: int,
    ) -> Order:

        return OrderFactory._build(
            symbol=symbol,
            side=side,
            quantity=quantity,
            order_type=(
                OrderType.MARKET
            ),
        )

    @staticmethod
    def limit_order(
        symbol: str,
        side: OrderSide,
        quantity: int,
        limit_price: float,
    ) -> Order:

        return OrderFactory._build(
            symbol=symbol,
            side=side,
            quantity=quantity,
            order_type=(
                OrderType.LIMIT
            ),
            limit_price=limit_price,
        )

    @staticmethod
    def stop_order(
        symbol: str,
        side: OrderSide,
        quantity: int,
        stop_price: float,
    ) -> Order:

        return OrderFactory._build(
            symbol=symbol,
            side=side,
            quantity=quantity,
            order_type=(
                OrderType.STOP
            ),
            stop_price=stop_price,
        )

    @staticmethod
    def _build(
        symbol: str,
        side: OrderSide,
        quantity: int,
        order_type: OrderType,
        limit_price: float | None = None,
        stop_price: float | None = None,
    ) -> Order:

        OrderValidator.validate(
            symbol=symbol,
            quantity=quantity,
            order_type=order_type,
            limit_price=limit_price,
            stop_price=stop_price,
        )

        return Order(
            order_id=str(
                uuid4(),
            ),
            symbol=symbol.upper(),
            side=side,
            order_type=order_type,
            quantity=quantity,
            limit_price=limit_price,
            stop_price=stop_price,
            created_at=(
                datetime.utcnow()
            ),
        )


class OrderValidator:
    """
    Validation rules for execution
    simulator orders.
    """

    @staticmethod
    def validate(
        symbol: str,
        quantity: int,
        order_type: OrderType,
        limit_price: float | None,
        stop_price: float | None,
    ) -> None:

        if not symbol.strip():

            raise OrderValidationError(
                "Symbol cannot be empty."
            )

        if quantity <= 0:

            raise OrderValidationError(
                "Quantity must be positive."
            )

        if (
            order_type
            == OrderType.LIMIT
        ):

            if (
                limit_price is None
                or limit_price <= 0
            ):

                raise OrderValidationError(
                    "Limit orders require "
                    "a positive limit price."
                )

        if (
            order_type
            == OrderType.STOP
        ):

            if (
                stop_price is None
                or stop_price <= 0
            ):

                raise OrderValidationError(
                    "Stop orders require "
                    "a positive stop price."
                )


class OrderManager:
    """
    Manages the lifecycle of orders
    within the execution simulator.
    """

    def __init__(
        self,
    ) -> None:

        self.orders: dict[
            str,
            Order,
        ] = {}

    def submit(
        self,
        order: Order,
    ) -> Order:

        self.orders[
            order.order_id
        ] = order

        return order

    def cancel(
        self,
        order_id: str,
    ) -> Order:

        order = self.get(
            order_id,
        )

        if (
            order.status
            == OrderStatus.FILLED
        ):

            raise ValueError(
                "Filled orders "
                "cannot be cancelled."
            )

        order.status = (
            OrderStatus.CANCELLED
        )

        return order

    def mark_filled(
        self,
        order_id: str,
    ) -> Order:

        order = self.get(
            order_id,
        )

        order.status = (
            OrderStatus.FILLED
        )

        return order

    def reject(
        self,
        order_id: str,
    ) -> Order:

        order = self.get(
            order_id,
        )

        order.status = (
            OrderStatus.REJECTED
        )

        return order

    def get(
        self,
        order_id: str,
    ) -> Order:

        if (
            order_id
            not in self.orders
        ):

            raise KeyError(
                f"Unknown order: "
                f"{order_id}"
            )

        return self.orders[
            order_id
        ]

    def pending_orders(
        self,
    ) -> list[Order]:

        return [
            order
            for order in (
                self.orders.values()
            )
            if (
                order.status
                == OrderStatus.PENDING
            )
        ]
