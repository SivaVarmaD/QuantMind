from datetime import datetime

import pytest

from quantmind.execution.portfolio import (
    ExecutionPortfolio,
)

from quantmind.execution.schemas import (
    Execution,
    OrderSide,
)


def create_execution(
    side: OrderSide,
):

    return Execution(
        order_id="ord_1",
        symbol="AAPL",
        side=side,
        quantity=10,
        execution_price=100.0,
        executed_at=datetime.utcnow(),
        commission=1.0,
    )


def test_buy_execution():

    portfolio = (
        ExecutionPortfolio()
    )

    portfolio.apply_execution(
        create_execution(
            OrderSide.BUY,
        )
    )

    assert (
        portfolio.position_quantity(
            "AAPL",
        )
        == 10
    )


def test_sell_execution():

    portfolio = (
        ExecutionPortfolio()
    )

    portfolio.apply_execution(
        create_execution(
            OrderSide.BUY,
        )
    )

    portfolio.apply_execution(
        create_execution(
            OrderSide.SELL,
        )
    )

    assert (
        portfolio.position_quantity(
            "AAPL",
        )
        == 0
    )


def test_insufficient_holdings():

    portfolio = (
        ExecutionPortfolio()
    )

    with pytest.raises(
        ValueError,
    ):

        portfolio.apply_execution(
            create_execution(
                OrderSide.SELL,
            )
        )


def test_state():

    portfolio = (
        ExecutionPortfolio()
    )

    portfolio.apply_execution(
        create_execution(
            OrderSide.BUY,
        )
    )

    state = portfolio.state(
        {
            "AAPL": 110.0,
        }
    )

    assert (
        state.total_equity
        > 0
    )

    assert (
        "AAPL"
        in state.positions
    )
