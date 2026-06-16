from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel
from pydantic import Field


class Trade(BaseModel):
    """
    Executed trade during a backtest.
    """

    timestamp: datetime

    symbol: str

    side: str

    quantity: int

    price: float

    transaction_cost: float = 0.0

    slippage_cost: float = 0.0


class PortfolioSnapshot(BaseModel):
    """
    Portfolio state at a point in time.
    """

    timestamp: datetime

    cash: float

    positions_value: float

    total_equity: float


class BacktestConfiguration(BaseModel):
    """
    Backtest execution settings.
    """

    initial_capital: float = Field(
        gt=0,
        default=100_000,
    )

    transaction_cost_pct: float = Field(
        ge=0,
        default=0.001,
    )

    slippage_pct: float = Field(
        ge=0,
        default=0.0005,
    )


class PerformanceMetrics(BaseModel):
    """
    Summary performance metrics.
    """

    sharpe_ratio: float

    sortino_ratio: float

    maximum_drawdown: float

    cagr: float

    win_rate: float

    volatility: float

    alpha: float

    beta: float


class BacktestResult(BaseModel):
    """
    Final backtest output.
    """

    trades: list[Trade]

    portfolio_history: list[
        PortfolioSnapshot
    ]

    metrics: PerformanceMetrics

    total_return: float
