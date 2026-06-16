from __future__ import annotations

import json
import logging
import sys
from datetime import datetime
from typing import Any


class JsonFormatter(
    logging.Formatter,
):
    """
    Structured JSON formatter for
    QuantMind services.
    """

    def format(
        self,
        record: logging.LogRecord,
    ) -> str:

        payload: dict[
            str,
            Any,
        ] = {
            "timestamp": (
                datetime.utcnow()
                .isoformat()
            ),
            "level": (
                record.levelname
            ),
            "logger": (
                record.name
            ),
            "message": (
                record.getMessage()
            ),
            "module": (
                record.module
            ),
            "function": (
                record.funcName
            ),
            "line": (
                record.lineno
            ),
        }

        request_id = getattr(
            record,
            "request_id",
            None,
        )

        workflow_id = getattr(
            record,
            "workflow_id",
            None,
        )

        symbol = getattr(
            record,
            "symbol",
            None,
        )

        if request_id:

            payload[
                "request_id"
            ] = request_id

        if workflow_id:

            payload[
                "workflow_id"
            ] = workflow_id

        if symbol:

            payload[
                "symbol"
            ] = symbol

        if record.exc_info:

            payload[
                "exception"
            ] = self.formatException(
                record.exc_info,
            )

        return json.dumps(
            payload,
            default=str,
        )


def configure_logging(
    level: str = "INFO",
) -> None:
    """
    Configure application-wide
    structured logging.
    """

    root_logger = (
        logging.getLogger()
    )

    root_logger.handlers.clear()

    root_logger.setLevel(
        level.upper(),
    )

    handler = (
        logging.StreamHandler(
            sys.stdout,
        )
    )

    handler.setFormatter(
        JsonFormatter(),
    )

    root_logger.addHandler(
        handler,
    )


def get_logger(
    name: str,
) -> logging.Logger:
    """
    Retrieve named logger.
    """

    return logging.getLogger(
        name,
    )


class LoggerAdapter(
    logging.LoggerAdapter,
):
    """
    Context-aware logger adapter.
    """

    def process(
        self,
        msg,
        kwargs,
    ):

        extra = kwargs.get(
            "extra",
            {},
        )

        extra.update(
            self.extra,
        )

        kwargs[
            "extra"
        ] = extra

        return (
            msg,
            kwargs,
        )


def get_context_logger(
    name: str,
    **context,
) -> LoggerAdapter:
    """
    Create logger enriched with
    contextual information.
    """

    return LoggerAdapter(
        get_logger(
            name,
        ),
        context,
    )
