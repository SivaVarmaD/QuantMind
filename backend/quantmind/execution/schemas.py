from __future__ import annotations

from datetime import datetime
from enum import Enum

from pydantic import BaseModel
from pydantic import Field


class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderType(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"
    STOP = "STOP"


class OrderStatus(str, Enum):
    PENDING = "PENDING"
    FILLED = "FILLED"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"


class Order(BaseModel):
    """
    Base order representation used by
    the execution simulator.
    """

    order_id: str

    symbol: str

    side: OrderSide

    order_type: OrderType

    quantity: int = Field(
        gt=0,
    )

    created_at: datetime

    limit_price: float | None = Field(
        default=None,
        gt=0,
    )

    stop_price: float | None = Field(
        default=None,
        gt=0,
    )

    status: OrderStatus = (
        OrderStatus.PENDING
    )


class Execution(BaseModel):
    """
    Represents an executed fill.
    """

    order_id: str

    symbol: str

    side: OrderSide

    quantity: int

    execution_price: float

    executed_at: datetime

    commission: float = 0.0


class Position(BaseModel):
    """
    Tracks portfolio holdings.
    """

    symbol: str

    quantity: int = 0

    average_price: float = 0.0


class AccountState(BaseModel):
    """
    Current portfolio state within the
    execution simulator.
    """

    cash: float = Field(
        ge=0,
    )

    positions: dict[
        str,
        Position,
    ] = Field(
        default_factory=dict,
    )

    total_market_value: float = 0.0

    total_equity: float = 0.0


class SimulationResult(BaseModel):
    """
    Summary returned after a simulation
    run completes.
    """

    executions: list[
        Execution
    ]

    account_state: AccountState

    filled_orders: int

    rejected_orders: int
