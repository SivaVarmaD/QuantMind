import pytest

from quantmind.execution.orders import (
    OrderFactory,
    OrderManager,
    OrderValidationError,
)

from quantmind.execution.schemas import (
    OrderSide,
    OrderStatus,
)


def test_market_order():

    order = (
        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=100,
        )
    )

    assert (
        order.quantity
        == 100
    )


def test_limit_order():

    order = (
        OrderFactory.limit_order(
            symbol="MSFT",
            side=OrderSide.SELL,
            quantity=50,
            limit_price=450,
        )
    )

    assert (
        order.limit_price
        == 450
    )


def test_stop_order():

    order = (
        OrderFactory.stop_order(
            symbol="NVDA",
            side=OrderSide.SELL,
            quantity=20,
            stop_price=110,
        )
    )

    assert (
        order.stop_price
        == 110
    )


def test_invalid_quantity():

    with pytest.raises(
        OrderValidationError,
    ):

        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=0,
        )


def test_order_submission():

    manager = OrderManager()

    order = (
        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
        )
    )

    manager.submit(
        order,
    )

    assert (
        manager.get(
            order.order_id,
        )
        == order
    )


def test_order_cancellation():

    manager = OrderManager()

    order = (
        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
        )
    )

    manager.submit(
        order,
    )

    cancelled = (
        manager.cancel(
            order.order_id,
        )
    )

    assert (
        cancelled.status
        == OrderStatus.CANCELLED
    )


def test_mark_filled():

    manager = OrderManager()

    order = (
        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
        )
    )

    manager.submit(
        order,
    )

    filled = (
        manager.mark_filled(
            order.order_id,
        )
    )

    assert (
        filled.status
        == OrderStatus.FILLED
    )
