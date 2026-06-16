from __future__ import annotations

from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import JSON
from sqlalchemy import String
from sqlalchemy import desc
from sqlalchemy.orm import Session

from quantmind.storage.postgres import (
    Base,
)


class TraceRecord(Base):
    """
    Persistence model for orchestrator
    execution traces.
    """

    __tablename__ = "execution_traces"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    workflow_id = Column(
        String(128),
        nullable=False,
        unique=True,
        index=True,
    )

    request_id = Column(
        String(128),
        nullable=False,
        index=True,
    )

    symbol = Column(
        String(32),
        nullable=False,
        index=True,
    )

    trace_data = Column(
        JSON,
        nullable=False,
    )

    # NOTE: the Python attribute is named ``trace_metadata`` (not ``metadata``)
    # because ``metadata`` is reserved on the SQLAlchemy declarative ``Base``
    # (it is the ``MetaData`` object). The underlying DB column is still
    # named "metadata" via the explicit Column name argument.
    trace_metadata = Column(
        "metadata",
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


class TraceRepository:
    """
    Repository responsible for
    execution trace persistence.
    """

    def __init__(
        self,
        session: Session,
    ) -> None:

        self.session = session

    def create(
        self,
        *,
        workflow_id: str,
        request_id: str,
        symbol: str,
        trace_data: dict,
        metadata: dict | None = None,
    ) -> TraceRecord:

        record = TraceRecord(
            workflow_id=workflow_id,
            request_id=request_id,
            symbol=symbol.upper(),
            trace_data=trace_data,
            trace_metadata=metadata or {},
        )

        self.session.add(
            record,
        )

        self.session.flush()

        self.session.refresh(
            record,
        )

        return record

    def get_by_workflow(
        self,
        workflow_id: str,
    ) -> TraceRecord | None:

        return (
            self.session.query(
                TraceRecord,
            )
            .filter(
                TraceRecord.workflow_id
                == workflow_id
            )
            .first()
        )

    def list_by_symbol(
        self,
        symbol: str,
        limit: int = 50,
    ) -> list[TraceRecord]:

        return (
            self.session.query(
                TraceRecord,
            )
            .filter(
                TraceRecord.symbol
                == symbol.upper()
            )
            .order_by(
                desc(
                    TraceRecord.created_at
                )
            )
            .limit(limit)
            .all()
        )

    def list_by_request(
        self,
        request_id: str,
    ) -> list[TraceRecord]:

        return (
            self.session.query(
                TraceRecord,
            )
            .filter(
                TraceRecord.request_id
                == request_id
            )
            .order_by(
                desc(
                    TraceRecord.created_at
                )
            )
            .all()
        )

    def delete(
        self,
        workflow_id: str,
    ) -> bool:

        record = (
            self.get_by_workflow(
                workflow_id,
            )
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
                TraceRecord,
            )
            .count()
        )
