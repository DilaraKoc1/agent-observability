from agents.research_agent import run_agent
import time
import json


start_time = time.perf_counter()
answer = None
error_message = None
try:
    answer = run_agent("RAG")
    status = "success"
except ValueError as e:
    status = "error"
    error_message = str(e)
end_time = time.perf_counter()


duration_ms = (end_time - start_time) * 1000
run_data = {"agent_name": "research_agent", "status": status, "error_message": error_message, "duration_ms": duration_ms}
run_json = json.dumps(run_data)
with open("agent_runs.jsonl", "a", encoding="utf-8") as file:
    file.write(run_json + "\n")

if answer is not None:
    print(answer)

print(run_json)