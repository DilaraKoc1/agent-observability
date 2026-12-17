import time
from datetime import datetime, timezone
from uuid import uuid4

def search_information(theme: str) -> list[str]:
    if theme == "":
        raise ValueError("Theme must not be empty")
    first_result = f"Introduction to the Theme {theme}"
    second_result = f"Looking deeper into {theme}"
    third_result = f"Getting started with {theme}"
    return [first_result, second_result, third_result]


def process_information(results: list[str]) -> str:
    return "\n".join(results)


def generate_response(results: str) -> str:
    return "Research summary" + "\n\n" + results


def execute_span(func, value, spans: list[dict], parent_span_id: str | None = None):
    span_id = str(uuid4())
    status = "error"
    error_message = None
    started_at = datetime.now(timezone.utc).isoformat()
    start_time = time.perf_counter()
    try:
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


def run_agent(theme: str, spans: list[dict], root_span_id: str) -> str:
    searched_information = execute_span(search_information, theme, spans, root_span_id)
    processed_text = execute_span(process_information, searched_information, spans, root_span_id)
    generated_response = execute_span(generate_response, processed_text, spans, root_span_id)
    return generated_response