from __future__ import annotations

import uuid
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime
from time import perf_counter
from typing import Any
from typing import Generator


@dataclass(slots=True)
class Span:
    """
    Represents a trace span.
    """

    trace_id: str

    span_id: str

    name: str

    start_time: datetime

    end_time: datetime | None = None

    duration_seconds: float | None = None

    metadata: dict[str, Any] | None = None


class Tracer:
    """
    Lightweight tracing implementation
    for QuantMind workflows.
    """

    def __init__(
        self,
    ) -> None:

        self._spans: list[
            Span
        ] = []

    @contextmanager
    def start_span(
        self,
        name: str,
        trace_id: (
            str | None
        ) = None,
        metadata: (
            dict[str, Any]
            | None
        ) = None,
    ) -> Generator[
        Span,
        None,
        None,
    ]:

        trace_id = (
            trace_id
            or str(
                uuid.uuid4()
            )
        )

        span = Span(
            trace_id=trace_id,
            span_id=str(
                uuid.uuid4()
            ),
            name=name,
            start_time=(
                datetime.utcnow()
            ),
            metadata=(
                metadata
                or {}
            ),
        )

        started = perf_counter()

        try:

            yield span

        finally:

            span.end_time = (
                datetime.utcnow()
            )

            span.duration_seconds = (
                perf_counter()
                - started
            )

            self._spans.append(
                span,
            )

    def spans(
        self,
    ) -> list[Span]:

        return list(
            self._spans,
        )

    def clear(
        self,
    ) -> None:

        self._spans.clear()
