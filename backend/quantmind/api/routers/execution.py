from __future__ import annotations

from datetime import datetime
from typing import Literal

from fastapi import APIRouter
from fastapi import Depends
from pydantic import BaseModel
from pydantic import Field

from quantmind.api.auth import (
    AuthenticatedUser,
    UserRole,
    require_roles,
)

from quantmind.api.dependencies import (
    get_execution_simulator,
)

from quantmind.api.rate_limit import (
    rate_limit,
)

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

router = APIRouter(
    prefix="/execution",
    tags=["Execution"],
)


class SubmitOrderRequest(
    BaseModel,
):
    symbol: str = Field(
        min_length=1,
        max_length=20,
    )

    side: Literal[
        "BUY",
        "SELL",
    ]

    order_type: Literal[
        "MARKET",
        "LIMIT",
        "STOP",
    ]

    quantity: int = Field(
        gt=0,
    )

    limit_price: float | None = None

    stop_price: float | None = None


class MarketUpdateRequest(
    BaseModel,
):
    symbol: str

    market_price: float = Field(
        gt=0,
    )


@router.post(
    "/orders",
    summary="Submit simulated order",
)
async def submit_order(
    request: SubmitOrderRequest,
    _: AuthenticatedUser = Depends(
        require_roles(
            [
                UserRole.ADMIN,
                UserRole.ANALYST,
            ]
        )
    ),
    __=Depends(
        rate_limit(),
    ),
    simulator: ExecutionSimulator = Depends(
        get_execution_simulator,
    ),
):
    """
    Submit an order to the execution
    simulator.
    """

    side = OrderSide(
        request.side,
    )

    if (
        request.order_type
        == "MARKET"
    ):

        order = (
            OrderFactory.market_order(
                symbol=request.symbol,
                side=side,
                quantity=(
                    request.quantity
                ),
            )
        )

    elif (
        request.order_type
        == "LIMIT"
    ):

        order = (
            OrderFactory.limit_order(
                symbol=request.symbol,
                side=side,
                quantity=(
                    request.quantity
                ),
                limit_price=(
                    request.limit_price
                ),
            )
        )

    else:

        order = (
            OrderFactory.stop_order(
                symbol=request.symbol,
                side=side,
                quantity=(
                    request.quantity
                ),
                stop_price=(
                    request.stop_price
                ),
            )
        )

    simulator.submit_order(
        order,
    )

    return {
        "order_id":
        order.order_id,
        "status":
        order.status.value,
    }


@router.post(
    "/market-update",
    summary="Process market update",
)
async def process_market_update(
    request: MarketUpdateRequest,
    _: AuthenticatedUser = Depends(
        require_roles(
            [
                UserRole.ADMIN,
                UserRole.ANALYST,
            ]
        )
    ),
    __=Depends(
        rate_limit(),
    ),
    simulator: ExecutionSimulator = Depends(
        get_execution_simulator,
    ),
):
    """
    Feed market prices into the
    simulator.
    """

    executions = (
        simulator.process_market_update(
            symbol=request.symbol,
            market_price=(
                request.market_price
            ),
            timestamp=(
                datetime.utcnow()
            ),
        )
    )

    return {
        "executions": [
            execution.model_dump()
            for execution in executions
        ],
        "count": len(
            executions,
        ),
    }


@router.get(
    "/account",
    summary="Get account summary",
)
async def account_summary(
    simulator: ExecutionSimulator = Depends(
        get_execution_simulator,
    ),
):
    """
    Retrieve current simulator
    account information.
    """

    return simulator.account_summary()


@router.post(
    "/reset",
    summary="Reset simulator",
)
async def reset_simulator(
    _: AuthenticatedUser = Depends(
        require_roles(
            [
                UserRole.ADMIN,
            ]
        )
    ),
    simulator: ExecutionSimulator = Depends(
        get_execution_simulator,
    ),
):
    """
    Reset execution simulator state.
    """

    simulator.reset()

    return {
        "status":
        "reset",
    }


@router.get(
    "/health",
    summary="Execution service health",
)
async def execution_health():
    """
    Health endpoint for execution
    subsystem.
    """

    return {
        "service":
        "execution",
        "status":
        "healthy",
    }
