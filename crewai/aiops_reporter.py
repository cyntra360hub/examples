"""A CrewAI `task_callback`-compatible reporter: pass an instance to
`Crew(..., task_callback=AiOpsTaskReporter(client))` and every completed
task reports a task_started/task_completed pair to AiOps Enabler.

CrewAI's `task_callback` fires once, after a task finishes, with a
`TaskOutput` — it does not expose a separate "task started" hook or the
task's own wall-clock duration. This reporter therefore reports both
lifecycle events back-to-back at completion time, with `duration_ms=0`
(honest about what CrewAI actually gives us) unless the task's
`TaskOutput` carries timing info in a future CrewAI version, in which
case swap the `0` below for it. If your use case needs accurate
per-task duration, wrap the whole crew run with `aiops-wrap` instead
(see ../cron-aiops-wrap/), which times the real wall clock.
"""

from __future__ import annotations

import uuid
from typing import Any

from aiops_enabler import AiOpsClient, AiOpsError


class AiOpsTaskReporter:
    def __init__(self, client: AiOpsClient, *, category: str = "other") -> None:
        self._client = client
        self._category = category

    def __call__(self, task_output: Any) -> None:
        task_id = uuid.uuid4().hex
        outcome = "failure" if getattr(task_output, "raw", None) in (None, "") else "success"

        try:
            self._client.task_started(task_id=task_id)
            self._client.task_completed(
                task_id=task_id,
                outcome=outcome,  # type: ignore[arg-type]
                duration_ms=0,  # see module docstring: CrewAI doesn't expose per-task timing
                category=self._category,
            )
        except AiOpsError as exc:
            print(f"aiops: could not report task ({exc.status_code}): {exc.detail}")
