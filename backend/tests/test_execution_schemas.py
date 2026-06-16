from datetime import datetime

from quantmind.execution.schemas import (
    Order,
    OrderSide,
    OrderStatus,
    OrderType,
)


def test_order_creation():

    order = Order(
        order_id="ord_001",
        symbol="AAPL",
        side=OrderSide.BUY,
        order_type=OrderType.MARKET,
        quantity=100,
        created_at=datetime.utcnow(),
    )

    assert (
        order.status
        == OrderStatus.PENDING
    )

    assert (
        order.quantity
        == 100
    )


def test_limit_order():

    order = Order(
        order_id="ord_002",
        symbol="MSFT",
        side=OrderSide.SELL,
        order_type=OrderType.LIMIT,
        quantity=50,
        limit_price=450.0,
        created_at=datetime.utcnow(),
    )

    assert (
        order.limit_price
        == 450.0
    )
