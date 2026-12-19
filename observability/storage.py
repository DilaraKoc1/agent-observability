"""Store one JSON object per line in the current working directory."""

import json
from pathlib import Path

LOG_PATH = Path("agent_runs.jsonl")


def save_run(run_data: dict) -> None:
    """Append a completed run without replacing earlier entries."""
    with LOG_PATH.open("a", encoding="utf-8") as file:
        file.write(json.dumps(run_data) + "\n")
