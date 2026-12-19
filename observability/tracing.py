import time
from datetime import datetime, timezone
from uuid import uuid4


def execute_span(
        func,
        value,
        spans: list[dict],
        parent_span_id: str | None = None,
        pass_context: bool = False
):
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
    except ValueError as e:
        error_message = str(e)
        raise
    finally:
        end_time = time.perf_counter()
        duration_ms = (end_time - start_time) * 1000
        spans_log = {
            "span_name": func.__name__,
            "status": status,
            "error_message": error_message,
            "duration_ms": duration_ms,
            "started_at": started_at,
            "span_id": span_id,
            "parent_span_id": parent_span_id,
        }

        spans.append(spans_log)
    return result