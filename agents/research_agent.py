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


def run_agent(theme: str) -> str:
    result = search_information(theme)
    processed_text = process_information(result)
    answer = generate_response(processed_text)
    return answer