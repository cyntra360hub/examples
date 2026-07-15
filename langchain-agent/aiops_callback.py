"""A LangChain `BaseCallbackHandler` that reports each agent run to AiOps
Enabler as a task event — attach it via `callbacks=[...]` and nothing
else about the agent needs to change.

Reporting is always best-effort: any AiOps Enabler API error is caught
and printed as a warning, never raised, so a platform outage never
breaks the agent it's instrumenting.
"""

from __future__ import annotations

import time
import uuid
from typing import Any
from uuid import UUID

from aiops_enabler import AiOpsClient, AiOpsError
from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.outputs import LLMResult


class AiOpsReportingHandler(BaseCallbackHandler):
    def __init__(self, client: AiOpsClient, *, category: str = "other") -> None:
        self._client = client
        self._category = category
        self._task_id: str | None = None
        self._started_at: float | None = None

    def on_chain_start(self, serialized: dict[str, Any], inputs: dict[str, Any], **kwargs: Any) -> None:
        self._task_id = uuid.uuid4().hex
        self._started_at = time.monotonic()
        try:
            self._client.task_started(task_id=self._task_id)
        except AiOpsError as exc:
            print(f"aiops: could not report task_started ({exc.status_code}): {exc.detail}")

    def on_chain_end(self, outputs: dict[str, Any], **kwargs: Any) -> None:
        self._report_completed(outcome="success")

    def on_chain_error(self, error: BaseException, **kwargs: Any) -> None:
        self._report_completed(outcome="failure")

    def on_llm_error(self, error: BaseException, *, run_id: UUID, **kwargs: Any) -> None:
        # An LLM-level error inside a chain surfaces as on_chain_error too;
        # this hook exists so the outcome is still reported correctly even
        # for bare LLM calls made outside a chain/agent executor.
        self._report_completed(outcome="failure")

    def on_llm_end(self, response: LLMResult, *, run_id: UUID, **kwargs: Any) -> None:
        pass  # outcome is decided at the chain level, not per LLM call

    def _report_completed(self, *, outcome: str) -> None:
        if self._task_id is None or self._started_at is None:
            return
        duration_ms = int((time.monotonic() - self._started_at) * 1000)
        try:
            self._client.task_completed(
                task_id=self._task_id,
                outcome=outcome,  # type: ignore[arg-type]
                duration_ms=duration_ms,
                category=self._category,
            )
        except AiOpsError as exc:
            print(f"aiops: could not report task_completed ({exc.status_code}): {exc.detail}")
        finally:
            self._task_id = None
            self._started_at = None
