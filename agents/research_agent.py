from observability.tracing import execute_span


def prepare_query(theme: str) -> str:
    if theme == "":
        raise ValueError("Theme must not be empty")
    return theme


def retrieve_results(query: str) -> list[str]:
    first_result = f"Introduction to the Theme {query}"
    second_result = f"Looking deeper into {query}"
    third_result = f"Getting started with {query}"
    return [first_result, second_result, third_result]


def search_information(theme: str, spans: list[dict], span_id: str) -> list[str]:
    query = execute_span(
        prepare_query,
        theme,
        spans,
        parent_span_id=span_id,
    )

    results = execute_span(
        retrieve_results,
        query,
        spans,
        parent_span_id=span_id,
    )

    return results


def process_information(results: list[str]) -> str:
    return "\n".join(results)


def generate_response(results: str) -> str:
    return "Research summary" + "\n\n" + results


def run_agent(theme: str, spans: list[dict], root_span_id: str) -> str:
    searched_information = execute_span(search_information, theme, spans, root_span_id, pass_context=True)
    processed_text = execute_span(process_information, searched_information, spans, root_span_id)
    generated_response = execute_span(generate_response, processed_text, spans, root_span_id)
    return generated_response
