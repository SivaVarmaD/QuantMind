from quantmind.execution.matching import (
    MatchingEngine,
)

from quantmind.execution.orders import (
    OrderFactory,
)

from quantmind.execution.schemas import (
    OrderSide,
    OrderStatus,
)


def test_market_order_fill():

    engine = MatchingEngine()

    order = (
        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
        )
    )

    execution = engine.match(
        order,
        market_price=100,
    )

    assert (
        execution
        is not None
    )

    assert (
        execution.execution_price
        == 100
    )

    assert (
        order.status
        == OrderStatus.FILLED
    )


def test_limit_buy_fill():

    engine = MatchingEngine()

    order = (
        OrderFactory.limit_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
            limit_price=105,
        )
    )

    execution = engine.match(
        order,
        market_price=100,
    )

    assert (
        execution
        is not None
    )


def test_limit_buy_no_fill():

    engine = MatchingEngine()

    order = (
        OrderFactory.limit_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
            limit_price=95,
        )
    )

    execution = engine.match(
        order,
        market_price=100,
    )

    assert execution is None


def test_limit_sell_fill():

    engine = MatchingEngine()

    order = (
        OrderFactory.limit_order(
            symbol="AAPL",
            side=OrderSide.SELL,
            quantity=10,
            limit_price=95,
        )
    )

    execution = engine.match(
        order,
        market_price=100,
    )

    assert (
        execution
        is not None
    )


def test_stop_sell_fill():

    engine = MatchingEngine()

    order = (
        OrderFactory.stop_order(
            symbol="AAPL",
            side=OrderSide.SELL,
            quantity=10,
            stop_price=90,
        )
    )

    execution = engine.match(
        order,
        market_price=85,
    )

    assert (
        execution
        is not None
    )


def test_stop_sell_no_fill():

    engine = MatchingEngine()

    order = (
        OrderFactory.stop_order(
            symbol="AAPL",
            side=OrderSide.SELL,
            quantity=10,
            stop_price=90,
        )
    )

    execution = engine.match(
        order,
        market_price=100,
    )

    assert execution is None
