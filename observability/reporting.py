"""Display a trace tree and summarize the duration of its leaf operations."""


def find_root_span(spans: list[dict]) -> dict | None:
    """Return the first span without a parent, or None if none exists."""
    for span in spans:
        if span["parent_span_id"] is None:
            return span
    return None


def find_child_spans(spans: list[dict], parent_span_id: str) -> list[dict]:
    """Return direct children in the order they were recorded."""
    return [span for span in spans if span["parent_span_id"] == parent_span_id]


def print_span_tree(span: dict, spans: list[dict], depth: int = 0) -> None:
    """Print a span and its descendants, indenting each level by four spaces."""
    indent = "    " * depth
    name = span["span_name"]
    status = span["status"].upper()
    duration_ms = span["duration_ms"]
    print(f"{indent}{name} [{status}] {duration_ms:.4f} ms")

    children = find_child_spans(spans, span["span_id"])
    error_message = span["error_message"]
    if error_message is not None and not children:
        print(f"{indent}    Error: {error_message}")

    for child in children:
        print_span_tree(child, spans, depth + 1)


def find_leaf_spans(spans: list[dict]) -> list[dict]:
    """Identify leaves by collecting all parent IDs in a single pass."""
    parent_ids = {span["parent_span_id"] for span in spans}
    return [span for span in spans if span["span_id"] not in parent_ids]


def find_slowest_span(leaf_spans: list[dict]) -> dict | None:
    """Return the first longest-running leaf, or None for an empty list."""
    return max(leaf_spans, key=lambda span: span["duration_ms"], default=None)


def print_run_report(answer: str | None, run_data: dict) -> None:
    """Show the answer, trace hierarchy and slowest leaf for one run."""
    if answer is not None:
        print(answer)

    spans = run_data["spans"]
    root_span = find_root_span(spans)
    if root_span is None:
        print("No root span found.")
        return

    print("\nExecution Trace\n")
    print_span_tree(root_span, spans)

    leaf_spans = find_leaf_spans(spans)
    slowest_span = find_slowest_span(leaf_spans)
    if slowest_span is None:
        print("No slowest span found.")
        return

    total_ms = run_data["duration_ms"]
    slowest_name = slowest_span["span_name"]
    slowest_ms = slowest_span["duration_ms"]
    print("\nPerformance Summary\n")
    print(f"Total duration: {total_ms:.4f} ms")
    print(f"Total spans: {len(spans)}")
    print(f"Leaf spans: {len(leaf_spans)}")
    print(f"Slowest operation: {slowest_name} ({slowest_ms:.4f} ms)")
