"""Simulate a research workflow without making external requests."""

from observability.tracing import execute_span


def prepare_query(theme: str) -> str:
    """Return the theme or raise ValueError for an empty query."""
    if theme == "":
        raise ValueError("Theme must not be empty")
    return theme


def retrieve_results(query: str) -> list[str]:
    """Build three sample results for a validated query."""
    return [
        f"Introduction to the Theme {query}",
        f"Looking deeper into {query}",
        f"Getting started with {query}",
    ]


def search_information(theme: str, spans: list[dict], span_id: str) -> list[str]:
    """Record query preparation and retrieval as children of the search span."""
    query = execute_span(prepare_query, theme, spans, parent_span_id=span_id)
    return execute_span(retrieve_results, query, spans, parent_span_id=span_id)


def process_information(results: list[str]) -> str:
    """Combine the search results into one line per result."""
    return "\n".join(results)


def generate_response(results: str) -> str:
    """Add the summary heading to the processed results."""
    return f"Research summary\n\n{results}"


def run_agent(theme: str, spans: list[dict], root_span_id: str) -> str:
    """Return the summary and append each completed operation to spans."""
    results = execute_span(
        search_information, theme, spans, root_span_id, pass_context=True
    )
    text = execute_span(process_information, results, spans, root_span_id)
    return execute_span(generate_response, text, spans, root_span_id)
