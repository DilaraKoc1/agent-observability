"""Summarize successful and failed runs in the local JSONL log."""

import json

from observability.storage import LOG_PATH


def main() -> None:
    """Count runs line by line so the entire log need not fit in memory."""
    success_count = 0
    error_count = 0
    try:
        with LOG_PATH.open(encoding="utf-8") as file:
            for line in file:
                status = json.loads(line)["status"]
                if status == "success":
                    success_count += 1
                elif status == "error":
                    error_count += 1
    except FileNotFoundError:
        print("No runs logged yet. Run run_demo.py first.")
        return

    print(f"Successful runs: {success_count}")
    print(f"Failed runs: {error_count}")


if __name__ == "__main__":
    main()
