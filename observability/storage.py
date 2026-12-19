import json


def save_run(run_data: dict) -> None:
    run_json = json.dumps(run_data)
    with open("agent_runs.jsonl", "a", encoding="utf-8") as file:
        file.write(run_json + "\n")
