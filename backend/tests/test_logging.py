import json
import logging

from quantmind.observability.logging import (
    JsonFormatter,
    LoggerAdapter,
    configure_logging,
    get_context_logger,
)


def test_json_formatter():

    formatter = JsonFormatter()

    record = logging.LogRecord(
        name="quantmind",
        level=logging.INFO,
        pathname=__file__,
        lineno=42,
        msg="test message",
        args=(),
        exc_info=None,
    )

    formatted = formatter.format(
        record,
    )

    payload = json.loads(
        formatted,
    )

    assert (
        payload["logger"]
        == "quantmind"
    )

    assert (
        payload["level"]
        == "INFO"
    )

    assert (
        payload["message"]
        == "test message"
    )

    assert (
        "timestamp"
        in payload
    )


def test_json_formatter_with_context():

    formatter = JsonFormatter()

    record = logging.LogRecord(
        name="quantmind",
        level=logging.INFO,
        pathname=__file__,
        lineno=10,
        msg="workflow event",
        args=(),
        exc_info=None,
    )

    record.request_id = (
        "req_001"
    )

    record.workflow_id = (
        "wf_001"
    )

    record.symbol = (
        "AAPL"
    )

    formatted = formatter.format(
        record,
    )

    payload = json.loads(
        formatted,
    )

    assert (
        payload["request_id"]
        == "req_001"
    )

    assert (
        payload["workflow_id"]
        == "wf_001"
    )

    assert (
        payload["symbol"]
        == "AAPL"
    )


def test_configure_logging():

    configure_logging(
        level="DEBUG",
    )

    logger = logging.getLogger()

    assert (
        logger.level
        == logging.DEBUG
    )

    assert (
        len(
            logger.handlers,
        )
        == 1
    )


def test_logger_adapter():

    base_logger = logging.getLogger(
        "quantmind",
    )

    adapter = LoggerAdapter(
        base_logger,
        {
            "request_id":
            "req_123",
        },
    )

    message, kwargs = (
        adapter.process(
            "message",
            {},
        )
    )

    assert (
        message
        == "message"
    )

    assert (
        kwargs["extra"][
            "request_id"
        ]
        == "req_123"
    )


def test_get_context_logger():

    logger = (
        get_context_logger(
            "quantmind",
            request_id="req_456",
            symbol="MSFT",
        )
    )

    assert isinstance(
        logger,
        LoggerAdapter,
    )

    assert (
        logger.extra[
            "request_id"
        ]
        == "req_456"
    )

    assert (
        logger.extra[
            "symbol"
        ]
        == "MSFT"
    )
