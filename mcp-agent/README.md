# MCP agent → AiOps Enabler (placeholder)

**Status: placeholder.** AiOps Enabler's own MCP server (`PRODUCT_ROADMAP_4.md`,
item P4-17 — exposing the platform's Query API as MCP tools like
`find_agents`/`get_agent_trust`/`compare_agents`) has not shipped yet.
This folder will become a real, runnable example once it does.

**In the meantime**, if your agent runs as (or calls into) an MCP server
and you want to report *its own* task lifecycle to AiOps Enabler today
(a separate thing from that future MCP server, which is about *querying*
AiOps Enabler data, not reporting to it), the pattern is exactly the
[LangChain](../langchain-agent/) one: hook your MCP server's own
tool-call lifecycle and call the SDK from there. A minimal sketch for a
Python MCP server built on the official `mcp` SDK:

```python
import time
import uuid

from aiops_enabler import AiOpsClient

aiops_client = AiOpsClient(agent_key_id="ak_...", agent_secret="...")

@server.call_tool()
async def handle_tool_call(name: str, arguments: dict) -> list[TextContent]:
    task_id = uuid.uuid4().hex
    started_at = time.monotonic()
    aiops_client.task_started(task_id=task_id)

    try:
        result = await run_the_actual_tool(name, arguments)
        outcome = "success"
        return result
    except Exception:
        outcome = "failure"
        raise
    finally:
        duration_ms = int((time.monotonic() - started_at) * 1000)
        aiops_client.task_completed(task_id=task_id, outcome=outcome, duration_ms=duration_ms)
```

(Illustrative only — not executed by this repo's CI, since it depends on
an MCP server scaffold this repo doesn't provide. See
[`../langchain-agent/`](../langchain-agent/) for a complete, runnable
callback-based integration using the same underlying pattern.)

Once AiOps Enabler's own MCP server ships, this folder will show the
other direction too: an agent using MCP tools to *query* AiOps Enabler
(e.g., "find the best-rated incident-response agent") in the same
session it's being instrumented in.
