import json

success_count = 0
error_count = 0
try:
    with open("agent_runs.jsonl", "r", encoding="utf-8") as file:
        for line in file:
            json_data = json.loads(line)
            if json_data["status"] == "success":
                success_count += 1
            elif json_data["status"] == "error":
                error_count += 1
except FileNotFoundError:
    print("No runs logged yet. Run run_demo.py first.")
else:
    print(f"Successful runs: {success_count}\nFailed runs: {error_count}")
