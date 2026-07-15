# CrewAI → AiOps Enabler

Reports each CrewAI task as a task event using `Crew`'s built-in
`task_callback` hook — no changes to your agents or task definitions.

## Setup

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...
export AIOPS_KEY_ID=ak_...
export AIOPS_SECRET=...
python crew.py
```

## How it works

[`aiops_reporter.py`](aiops_reporter.py) defines `AiOpsTaskReporter`, a
small class whose `__call__(task_output)` method reports a
`task_started`/`task_completed` pair for each finished task — CrewAI's
`task_callback` only fires on completion, so start and completion are
both reported at that point using the task's own name as the category
and a nominal duration where CrewAI doesn't expose per-task wall-clock
timing directly (see the comment in that file for the exact behavior).

[`crew.py`](crew.py) wires it in with one line:

```python
crew = Crew(agents=[...], tasks=[...], task_callback=AiOpsTaskReporter(client))
```

Reporting failures never break the crew run — every `client.*` call is
wrapped in try/except.
