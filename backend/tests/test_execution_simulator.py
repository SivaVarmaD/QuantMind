from quantmind.execution.orders import (
    OrderFactory,
)

from quantmind.execution.schemas import (
    OrderSide,
    OrderStatus,
)

from quantmind.execution.simulator import (
    ExecutionSimulator,
)


def test_submit_market_order():

    simulator = (
        ExecutionSimulator()
    )

    order = (
        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
        )
    )

    submitted = (
        simulator.submit_order(
            order,
        )
    )

    assert (
        submitted.order_id
        == order.order_id
    )

    assert (
        len(
            simulator.order_manager.orders
        )
        == 1
    )


def test_market_order_execution():

    simulator = (
        ExecutionSimulator()
    )

    order = (
        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
        )
    )

    simulator.submit_order(
        order,
    )

    executions = (
        simulator.process_market_update(
            symbol="AAPL",
            market_price=100.0,
        )
    )

    assert (
        len(executions)
        == 1
    )

    assert (
        order.status
        == OrderStatus.FILLED
    )

    assert (
        simulator.portfolio
        .position_quantity(
            "AAPL",
        )
        == 10
    )


def test_limit_order_execution():

    simulator = (
        ExecutionSimulator()
    )

    order = (
        OrderFactory.limit_order(
            symbol="MSFT",
            side=OrderSide.BUY,
            quantity=5,
            limit_price=105.0,
        )
    )

    simulator.submit_order(
        order,
    )

    executions = (
        simulator.process_market_update(
            symbol="MSFT",
            market_price=100.0,
        )
    )

    assert (
        len(executions)
        == 1
    )

    assert (
        order.status
        == OrderStatus.FILLED
    )


def test_limit_order_not_filled():

    simulator = (
        ExecutionSimulator()
    )

    order = (
        OrderFactory.limit_order(
            symbol="MSFT",
            side=OrderSide.BUY,
            quantity=5,
            limit_price=95.0,
        )
    )

    simulator.submit_order(
        order,
    )

    executions = (
        simulator.process_market_update(
            symbol="MSFT",
            market_price=100.0,
        )
    )

    assert (
        len(executions)
        == 0
    )

    assert (
        order.status
        == OrderStatus.PENDING
    )


def test_order_cancellation():

    simulator = (
        ExecutionSimulator()
    )

    order = (
        OrderFactory.market_order(
            symbol="GOOG",
            side=OrderSide.BUY,
            quantity=3,
        )
    )

    simulator.submit_order(
        order,
    )

    cancelled = (
        simulator.cancel_order(
            order.order_id,
        )
    )

    assert (
        cancelled.status
        == OrderStatus.CANCELLED
    )


def test_account_summary():

    simulator = (
        ExecutionSimulator()
    )

    order = (
        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
        )
    )

    simulator.submit_order(
        order,
    )

    simulator.process_market_update(
        symbol="AAPL",
        market_price=100.0,
    )

    summary = (
        simulator.account_summary(
            {
                "AAPL": 110.0,
            }
        )
    )

    assert (
        "cash"
        in summary
    )

    assert (
        "equity"
        in summary
    )

    assert (
        summary["positions"]
        == 1
    )


def test_simulation_result():

    simulator = (
        ExecutionSimulator()
    )

    order = (
        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
        )
    )

    simulator.submit_order(
        order,
    )

    simulator.process_market_update(
        symbol="AAPL",
        market_price=100.0,
    )

    result = (
        simulator.simulation_result(
            {
                "AAPL": 100.0,
            }
        )
    )

    assert (
        result.filled_orders
        == 1
    )

    assert (
        len(
            result.executions
        )
        == 1
    )


def test_reset():

    simulator = (
        ExecutionSimulator()
    )

    order = (
        OrderFactory.market_order(
            symbol="AAPL",
            side=OrderSide.BUY,
            quantity=10,
        )
    )

    simulator.submit_order(
        order,
    )

    simulator.reset()

    assert (
        len(
            simulator.executions
        )
        == 0
    )

    assert (
        len(
            simulator.order_manager.orders
        )
        == 0
    )


def test_health_check():

    simulator = (
        ExecutionSimulator()
    )

    health = (
        simulator.health_check()
    )

    assert (
        health["status"]
        == "healthy"
    )

    assert (
        health["component"]
        == "execution_simulator"
    )
