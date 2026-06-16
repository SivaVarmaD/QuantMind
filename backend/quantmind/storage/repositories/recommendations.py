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


class RecommendationRecord(Base):
    """
    Persistence model for generated
    recommendations.
    """

    __tablename__ = (
        "recommendations"
    )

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

    recommendation = Column(
        String(16),
        nullable=False,
    )

    confidence = Column(
        Float,
        nullable=False,
    )

    rationale = Column(
        String,
        nullable=False,
    )

    component_scores = Column(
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


class RecommendationRepository:
    """
    Repository responsible for
    recommendation persistence.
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
        recommendation: str,
        confidence: float,
        rationale: str,
        component_scores: (
            dict[str, Any]
        ),
    ) -> RecommendationRecord:
        """
        Persist a recommendation.
        """

        record = (
            RecommendationRecord(
                symbol=symbol.upper(),
                recommendation=(
                    recommendation
                ),
                confidence=(
                    confidence
                ),
                rationale=rationale,
                component_scores=(
                    component_scores
                ),
            )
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
        recommendation_id: int,
    ) -> (
        RecommendationRecord
        | None
    ):
        """
        Retrieve recommendation by id.
        """

        return (
            self.session.query(
                RecommendationRecord,
            )
            .filter(
                RecommendationRecord.id
                == recommendation_id
            )
            .first()
        )

    def latest_for_symbol(
        self,
        symbol: str,
    ) -> (
        RecommendationRecord
        | None
    ):
        """
        Retrieve latest recommendation
        for a symbol.
        """

        return (
            self.session.query(
                RecommendationRecord,
            )
            .filter(
                RecommendationRecord.symbol
                == symbol.upper()
            )
            .order_by(
                desc(
                    RecommendationRecord
                    .created_at
                )
            )
            .first()
        )

    def list_by_symbol(
        self,
        symbol: str,
        limit: int = 50,
    ) -> list[
        RecommendationRecord
    ]:
        """
        List recommendation history
        for a symbol.
        """

        return (
            self.session.query(
                RecommendationRecord,
            )
            .filter(
                RecommendationRecord.symbol
                == symbol.upper()
            )
            .order_by(
                desc(
                    RecommendationRecord
                    .created_at
                )
            )
            .limit(limit)
            .all()
        )

    def delete(
        self,
        recommendation_id: int,
    ) -> bool:
        """
        Delete recommendation.
        """

        record = self.get(
            recommendation_id,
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
        """
        Return total number of
        recommendations.
        """

        return int(
            self.session.query(
                RecommendationRecord,
            )
            .count()
        )
