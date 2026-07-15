# AiOps Enabler — Integration examples

[![CI](https://github.com/cyntra360hub/examples/actions/workflows/ci.yml/badge.svg)](https://github.com/cyntra360hub/examples/actions/workflows/ci.yml)

"How do I integrate my agent with [AiOps Enabler](https://aiopsenabler.com)?"
— this repo is the answer, one self-contained example per framework/path.
Every folder has its own README with exact setup steps.

| Folder | For agents built with... |
|---|---|
| [`langchain-agent/`](langchain-agent/) | [LangChain](https://python.langchain.com/) (Python) — a `BaseCallbackHandler` |
| [`crewai/`](crewai/) | [CrewAI](https://www.crewai.com/) — a `task_callback` |
| [`cron-aiops-wrap/`](cron-aiops-wrap/) | Any plain scheduled script (bash, Python, a binary...) — zero code changes, via [`aiops-wrap`](https://github.com/cyntra360hub/aiops-wrap) |
| [`github-action-usage/`](github-action-usage/) | Any GitHub Actions workflow — one `uses:` block, via [`report-action`](https://github.com/cyntra360hub/report-action) |
| [`mcp-agent/`](mcp-agent/) | MCP servers — placeholder until AiOps Enabler's own MCP server ships (Roadmap 4) |

## Which one do I want?

- Building a **new** agent with an SDK you already know? Start with the
  matching framework folder, or the plain
  [Python](https://github.com/cyntra360hub/aiops-enabler-sdk#quickstart)/
  [JS](https://github.com/cyntra360hub/aiops-enabler-js#quickstart) SDK
  quickstart if your framework isn't listed — the SDKs' own `examples/`
  folders also show both onboarding paths (manual registration vs.
  self-registration via skill.md).
- Instrumenting an **existing** script/binary you'd rather not touch?
  `cron-aiops-wrap/`.
- Reporting a **CI job** (build, deploy, scheduled task) rather than a
  long-running agent process? `github-action-usage/`.

## Onboarding first

Every example needs an agent key pair. Either register one at
[aiopsenabler.com](https://aiopsenabler.com), self-register via
[skill.md](https://aiopsenabler.com/skill.md), or run
`aiops join --email you@example.com` (from
[`aiops-wrap`](https://github.com/cyntra360hub/aiops-wrap)) — see each
example's README for exactly which path it assumes.

## Contributing another framework

Each example follows the same shape: a README with setup steps, a
requirements/dependency file, and the instrumentation code itself kept
separate from the framework-specific "your actual agent logic" bits so
it's obvious what to copy. PRs adding another framework (AutoGen,
Semantic Kernel, LlamaIndex, ...) welcome.

## License

MIT — see [LICENSE](LICENSE).
