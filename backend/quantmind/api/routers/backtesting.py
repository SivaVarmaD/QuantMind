from __future__ import annotations

from typing import Literal

import pandas as pd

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
    get_backtesting_engine,
)
from quantmind.api.rate_limit import (
    rate_limit,
)
from quantmind.backtesting.engine import (
    BacktestEngine,
)
from quantmind.backtesting.reports import (
    BacktestReportGenerator,
)
from quantmind.domain.enums import (
    TradingSignal,
)

router = APIRouter(
    prefix="/backtesting",
    tags=["Backtesting"],
)


class PricePoint(BaseModel):
    timestamp: str

    close: float = Field(
        gt=0,
    )


class BacktestRequest(BaseModel):
    symbol: str = Field(
        min_length=1,
        max_length=20,
    )

    market_data: list[
        PricePoint
    ]

    signals: list[
        Literal[
            "BUY",
            "SELL",
            "HOLD",
        ]
    ]

    position_size: int = Field(
        default=100,
        gt=0,
    )


@router.post(
    "",
    summary="Run historical backtest",
)
async def run_backtest(
    request: BacktestRequest,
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
    engine: BacktestEngine = Depends(
        get_backtesting_engine,
    ),
):
    """
    Run a historical simulation
    using supplied prices and
    strategy signals.
    """

    market_data = pd.DataFrame(
        [
            {
                "timestamp": point.timestamp,
                "close": point.close,
            }
            for point in (
                request.market_data
            )
        ]
    )

    market_data[
        "timestamp"
    ] = pd.to_datetime(
        market_data[
            "timestamp"
        ]
    )

    market_data = (
        market_data.set_index(
            "timestamp",
        )
    )

    signal_series = pd.Series(
        [
            TradingSignal[
                signal
            ]
            for signal in (
                request.signals
            )
        ]
    )

    result = engine.run(
        market_data=market_data,
        signals=signal_series,
        symbol=request.symbol,
        position_size=(
            request.position_size
        ),
    )

    report_generator = (
        BacktestReportGenerator()
    )

    report = (
        report_generator
        .generate_full_report(
            result,
        )
    )

    return {
        "symbol": (
            request.symbol.upper()
        ),
        "metrics": (
            result.metrics
            .model_dump()
        ),
        "total_return": (
            result.total_return
        ),
        "trades": len(
            result.trades,
        ),
        "report": report,
    }


@router.get(
    "/health",
    summary=(
        "Backtesting service health"
    ),
)
async def backtesting_health():
    """
    Health endpoint for the
    backtesting subsystem.
    """

    return {
        "service":
        "backtesting",
        "status":
        "healthy",
    }
