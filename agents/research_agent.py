import time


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


def run_agent(theme: str, span_data: dict) -> str:
    start_time = time.perf_counter()
    status = "error"
    try:
        result = search_information(theme)
        status = "success"
    finally:
        end_time = time.perf_counter()
        search_duration_ms = (end_time - start_time) * 1000
        print(f"Search time: {search_duration_ms}ms")
        span_data["span_name"] = "search_information"
        span_data["duration_ms"] = search_duration_ms
        span_data["status"] = status
    processed_text = process_information(result)
    answer = generate_response(processed_text)
    return answer
