# Agent Observability

I built this demo to see where a Python agent spends time and which step fails when a request goes wrong. The agent generates three sample search results locally. The timings come from real function calls.

## Run the demo

Use Python 3.10 or later. All dependencies are in the standard library.

```sh
git clone https://github.com/DilaraKoc1/agent-observability.git
cd agent-observability
python run_demo.py
```

The default topic is `RAG`. The script prints the answer followed by a trace.

```text
Execution Trace

research_agent [SUCCESS] 0.0213 ms
    search_information [SUCCESS] 0.0109 ms
        prepare_query [SUCCESS] 0.0004 ms
        retrieve_results [SUCCESS] 0.0007 ms
    process_information [SUCCESS] 0.0005 ms
    generate_response [SUCCESS] 0.0002 ms

Performance Summary

Total duration: 0.0213 ms
Total spans: 6
Leaf spans: 4
Slowest leaf span: retrieve_results (0.0007 ms)
```

Each line in the tree represents one timed call, or *span*. The summary compares only calls with no children. In this run, `retrieve_results` took the longest among those four calls. The time for `search_information` already includes both search steps.

## Follow a failed request

Pass an empty topic to trigger a validation error.

```sh
python -c "from run_demo import main; main('')"
```

```text
Execution Trace

research_agent [ERROR] 0.0140 ms
    search_information [ERROR] 0.0075 ms
        prepare_query [ERROR] 0.0014 ms
            Error: Theme must not be empty
```

One exception marks three spans as failed. It starts in `prepare_query` and propagates through both callers. Retrieval never runs.

## Inspect the log

Each run appends one JSON object to `agent_runs.jsonl` in the current directory. Run the following command from that same directory to count outcomes.

```sh
python inspect_runs.py
```

With a fresh log, the two examples above produce one successful run and one failed run.

## How the tree is built

[The tracer](observability/tracing.py) records each span in a `finally` block. Children finish before their parents, so the order in the log can differ from the order on screen. [The report](observability/reporting.py) finds the root by its `null` parent ID and follows the links between `parent_span_id` and `span_id` to print the tree.
