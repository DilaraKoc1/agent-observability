import time
from datetime import datetime, timezone
from uuid import uuid4

from agents.research_agent import run_agent
from observability.storage import save_run
from observability.reporting import print_run_report

trace_id = str(uuid4())
root_span_id = str(uuid4())
started_at = datetime.now(timezone.utc).isoformat()
start_time = time.perf_counter()
answer = None
spans = []
error_message = None
try:
    answer = run_agent("RAG", spans, root_span_id)
    status = "success"
except ValueError as e:
    status = "error"
    error_message = str(e)
end_time = time.perf_counter()


duration_ms = (end_time - start_time) * 1000

root_span = {
    "span_name": "research_agent",
    "status": status,
    "error_message": error_message,
    "duration_ms": duration_ms,
    "started_at": started_at,
    "span_id": root_span_id,
    "parent_span_id": None
}
spans.insert(0, root_span)

run_data = {
    "agent_name": "research_agent",
    "status": status,
    "error_message": error_message,
    "duration_ms": duration_ms,
    "started_at": started_at,
    "trace_id": trace_id,
    "spans": spans,
}

save_run(run_data)
print_run_report(answer, run_data)