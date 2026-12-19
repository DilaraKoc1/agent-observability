"""Run the research demo and save a trace for each invocation."""

import time
from datetime import datetime, timezone
from uuid import uuid4

from agents.research_agent import run_agent
from observability.reporting import print_run_report
from observability.storage import save_run

AGENT_NAME = "research_agent"


def main(theme: str = "RAG") -> None:
    """Run the agent, record the root span and display the completed trace."""
    trace_id = str(uuid4())
    root_span_id = str(uuid4())
    spans: list[dict] = []
    answer = None
    error_message = None
    started_at = datetime.now(timezone.utc).isoformat()
    start_time = time.perf_counter()
    try:
        answer = run_agent(theme, spans, root_span_id)
        status = "success"
    except ValueError as error:
        status = "error"
        error_message = str(error)

    duration_ms = (time.perf_counter() - start_time) * 1000
    root_span = {
        "span_name": AGENT_NAME,
        "status": status,
        "error_message": error_message,
        "duration_ms": duration_ms,
        "started_at": started_at,
        "span_id": root_span_id,
        "parent_span_id": None,
    }
    spans.insert(0, root_span)

    run_data = {
        "agent_name": AGENT_NAME,
        "status": status,
        "error_message": error_message,
        "duration_ms": duration_ms,
        "started_at": started_at,
        "trace_id": trace_id,
        "spans": spans,
    }
    save_run(run_data)
    print_run_report(answer, run_data)


if __name__ == "__main__":
    main()
