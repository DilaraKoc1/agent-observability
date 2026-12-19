import json


def print_run_report(answer: str | None, run_data: dict) -> None:
    if answer is not None:
        print(answer)

    print(json.dumps(run_data, indent=4))