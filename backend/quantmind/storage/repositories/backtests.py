from __future__ import annotations

from datetime import datetime
from typing import Any

from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import JSON
from sqlalchemy import String
from sqlalchemy import desc
from sqlalchemy.orm import Session

from quantmind.storage.postgres import (
    Base,
)


class BacktestRecord(Base):
    """
    Persistence model for backtesting
    executions.
    """

    __tablename__ = "backtests"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    symbol = Column(
        String(32),
        nullable=False,
        index=True,
    )

    strategy_name = Column(
        String(128),
        nullable=False,
    )

    total_return = Column(
        Float,
        nullable=False,
    )

    sharpe_ratio = Column(
        Float,
        nullable=False,
    )

    sortino_ratio = Column(
        Float,
        nullable=False,
    )

    maximum_drawdown = Column(
        Float,
        nullable=False,
    )

    win_rate = Column(
        Float,
        nullable=False,
    )

    cagr = Column(
        Float,
        nullable=False,
    )

    volatility = Column(
        Float,
        nullable=False,
    )

    alpha = Column(
        Float,
        nullable=False,
    )

    beta = Column(
        Float,
        nullable=False,
    )

    trade_count = Column(
        Integer,
        nullable=False,
    )

    report = Column(
        JSON,
        nullable=False,
        default=dict,
    )

    created_at = Column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
        index=True,
    )


class BacktestRepository:
    """
    Repository responsible for
    persisting backtest runs.
    """

    def __init__(
        self,
        session: Session,
    ) -> None:

        self.session = session

    def create(
        self,
        *,
        symbol: str,
        strategy_name: str,
        total_return: float,
        sharpe_ratio: float,
        sortino_ratio: float,
        maximum_drawdown: float,
        win_rate: float,
        cagr: float,
        volatility: float,
        alpha: float,
        beta: float,
        trade_count: int,
        report: dict[str, Any],
    ) -> BacktestRecord:

        record = BacktestRecord(
            symbol=symbol.upper(),
            strategy_name=(
                strategy_name
            ),
            total_return=(
                total_return
            ),
            sharpe_ratio=(
                sharpe_ratio
            ),
            sortino_ratio=(
                sortino_ratio
            ),
            maximum_drawdown=(
                maximum_drawdown
            ),
            win_rate=win_rate,
            cagr=cagr,
            volatility=(
                volatility
            ),
            alpha=alpha,
            beta=beta,
            trade_count=(
                trade_count
            ),
            report=report,
        )

        self.session.add(
            record,
        )

        self.session.flush()

        self.session.refresh(
            record,
        )

        return record

    def get(
        self,
        backtest_id: int,
    ) -> BacktestRecord | None:

        return (
            self.session.query(
                BacktestRecord,
            )
            .filter(
                BacktestRecord.id
                == backtest_id
            )
            .first()
        )

    def latest_for_symbol(
        self,
        symbol: str,
    ) -> BacktestRecord | None:

        return (
            self.session.query(
                BacktestRecord,
            )
            .filter(
                BacktestRecord.symbol
                == symbol.upper()
            )
            .order_by(
                desc(
                    BacktestRecord
                    .created_at
                )
            )
            .first()
        )

    def list_by_symbol(
        self,
        symbol: str,
        limit: int = 50,
    ) -> list[BacktestRecord]:

        return (
            self.session.query(
                BacktestRecord,
            )
            .filter(
                BacktestRecord.symbol
                == symbol.upper()
            )
            .order_by(
                desc(
                    BacktestRecord
                    .created_at
                )
            )
            .limit(limit)
            .all()
        )

    def delete(
        self,
        backtest_id: int,
    ) -> bool:

        record = self.get(
            backtest_id,
        )

        if record is None:

            return False

        self.session.delete(
            record,
        )

        return True

    def count(
        self,
    ) -> int:

        return int(
            self.session.query(
                BacktestRecord,
            )
            .count()
        )
