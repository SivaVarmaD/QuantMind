from __future__ import annotations

from datetime import datetime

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


class PortfolioSnapshot(Base):
    """
    Persistence model representing a
    simulated portfolio snapshot.
    """

    __tablename__ = "portfolio_snapshots"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    portfolio_id = Column(
        String(64),
        nullable=False,
        index=True,
    )

    cash = Column(
        Float,
        nullable=False,
    )

    total_market_value = Column(
        Float,
        nullable=False,
    )

    total_equity = Column(
        Float,
        nullable=False,
    )

    holdings = Column(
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


class PortfolioRepository:
    """
    Repository responsible for
    portfolio snapshot persistence.
    """

    def __init__(
        self,
        session: Session,
    ) -> None:

        self.session = session

    def create_snapshot(
        self,
        *,
        portfolio_id: str,
        cash: float,
        total_market_value: float,
        total_equity: float,
        holdings: dict,
    ) -> PortfolioSnapshot:

        snapshot = PortfolioSnapshot(
            portfolio_id=portfolio_id,
            cash=cash,
            total_market_value=(
                total_market_value
            ),
            total_equity=(
                total_equity
            ),
            holdings=holdings,
        )

        self.session.add(
            snapshot,
        )

        self.session.flush()

        self.session.refresh(
            snapshot,
        )

        return snapshot

    def get(
        self,
        snapshot_id: int,
    ) -> PortfolioSnapshot | None:

        return (
            self.session.query(
                PortfolioSnapshot,
            )
            .filter(
                PortfolioSnapshot.id
                == snapshot_id
            )
            .first()
        )

    def latest(
        self,
        portfolio_id: str,
    ) -> PortfolioSnapshot | None:

        return (
            self.session.query(
                PortfolioSnapshot,
            )
            .filter(
                PortfolioSnapshot.portfolio_id
                == portfolio_id
            )
            .order_by(
                desc(
                    PortfolioSnapshot
                    .created_at
                )
            )
            .first()
        )

    def history(
        self,
        portfolio_id: str,
        limit: int = 100,
    ) -> list[PortfolioSnapshot]:

        return (
            self.session.query(
                PortfolioSnapshot,
            )
            .filter(
                PortfolioSnapshot.portfolio_id
                == portfolio_id
            )
            .order_by(
                desc(
                    PortfolioSnapshot
                    .created_at
                )
            )
            .limit(limit)
            .all()
        )

    def delete(
        self,
        snapshot_id: int,
    ) -> bool:

        snapshot = self.get(
            snapshot_id,
        )

        if snapshot is None:

            return False

        self.session.delete(
            snapshot,
        )

        return True

    def count(
        self,
    ) -> int:

        return int(
            self.session.query(
                PortfolioSnapshot,
            )
            .count()
        )
