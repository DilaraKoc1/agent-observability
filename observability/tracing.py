"""Measure individual operations and link them to their parent spans."""

import time
from collections.abc import Callable
from datetime import datetime, timezone
from typing import TypeVar
from uuid import uuid4

Result = TypeVar("Result")


def execute_span(
    func: Callable[..., Result],
    value: object,
    spans: list[dict],
    parent_span_id: str | None = None,
    pass_context: bool = False,
) -> Result:
    """Run a named function and record its span even when it raises.

    With pass_context enabled, the function also receives the shared list
    and its own span ID so it can record nested operations.
    """
    span_id = str(uuid4())
    status = "error"
    error_message = None
    started_at = datetime.now(timezone.utc).isoformat()
    start_time = time.perf_counter()
    try:
        if pass_context:
            result = func(value, spans, span_id)
        else:
            result = func(value)
        status = "success"
    except ValueError as error:
        error_message = str(error)
        raise
    finally:
        duration_ms = (time.perf_counter() - start_time) * 1000
        span = {
            "span_name": func.__name__,
            "status": status,
            "error_message": error_message,
            "duration_ms": duration_ms,
            "started_at": started_at,
            "span_id": span_id,
            "parent_span_id": parent_span_id,
        }
        spans.append(span)
    return result
