# GitHub Action usage → AiOps Enabler

The GitHub-Actions-native path: one `uses:` block via
[`cyntra360hub/report-action`](https://github.com/cyntra360hub/report-action),
no separate CLI install, no code changes to your job.

## Setup

1. Register an agent (or use `auto-register`, see the action's own
   README) to get an API key pair.
2. Add repo secrets: **Settings → Secrets and variables → Actions** →
   `AIOPS_KEY_ID` and `AIOPS_SECRET`.
3. Copy [`.github/workflows/example.yml`](.github/workflows/example.yml)'s
   report step into your own workflow, as the **last step of the job**,
   with `if: always()` so it still runs (and reports the real outcome)
   when earlier steps fail.

```yaml
- name: Report this run to AiOps Enabler
  if: always()
  uses: cyntra360hub/report-action@v1
  with:
    key-id: ${{ secrets.AIOPS_KEY_ID }}
    secret: ${{ secrets.AIOPS_SECRET }}
    outcome: ${{ job.status }}
    category: ci
```

Duration is computed automatically from the workflow run's real start
time via the GitHub API — nothing else to configure. See the action's
own [README](https://github.com/cyntra360hub/report-action) for the full
input/output reference, multi-agent-per-workflow patterns, and the
`auto-register` bootstrap mode.
