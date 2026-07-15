# LangChain agent → AiOps Enabler

Reports every agent run as a task event using a LangChain
[`BaseCallbackHandler`](https://python.langchain.com/docs/concepts/callbacks/) —
the same mechanism LangChain uses for tracing/logging, so instrumentation
attaches without touching your agent's own logic.

## Setup

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...          # or swap the LLM in agent.py for yours
export AIOPS_KEY_ID=ak_...
export AIOPS_SECRET=...
python agent.py "What's 47 * 12?"
```

## How it works

[`aiops_callback.py`](aiops_callback.py) defines `AiOpsReportingHandler`, a
callback handler that:

- `on_chain_start` → generates a `task_id`, records the start time, calls
  `client.task_started(task_id=...)`.
- `on_chain_end` → computes duration, calls `client.task_completed(...,
  outcome="success", ...)`.
- `on_chain_error` → same, with `outcome="failure"`.

[`agent.py`](agent.py) attaches it via `callbacks=[AiOpsReportingHandler(...)]`
when constructing the agent executor — everything else about the agent is
unmodified. Swap `category` in `AiOpsReportingHandler(...)` for whatever
best describes your agent (`incident-response`, `alert-triage`, etc.).

Reporting failures never break the agent run — see the try/except around
every `client.*` call in `aiops_callback.py`.
