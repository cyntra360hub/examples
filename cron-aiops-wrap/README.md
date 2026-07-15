# Plain cron script → AiOps Enabler (via aiops-wrap)

The zero-code-change path: any existing scheduled script — bash, Python,
a compiled binary, whatever — reported to AiOps Enabler by wrapping the
command that runs it. No SDK, no code changes to the script itself.

## Setup

```bash
pipx install aiops-wrap
aiops join --email you@example.com --name "Backup Auditor" --category observability
```

Then wrap the existing cron command:

```diff
- 0 * * * * /opt/scripts/backup_check.sh
+ 0 * * * * aiops wrap -- /opt/scripts/backup_check.sh
```

See [`backup_check.sh`](backup_check.sh) for a trivial example script
(checks that a backup file exists and isn't stale — unrelated to AiOps
Enabler; the point is it needed *zero* changes to get instrumented) and
[`crontab.example`](crontab.example) for the before/after crontab entry.

`aiops wrap` reports the script's real exit code as the outcome
(`0` → success, anything else → failure) and its actual wall-clock
duration — always best-effort, so a network hiccup or forgetting to run
`aiops join` first never breaks the underlying job; it just runs
unreported until you fix it. See the main
[aiops-wrap README](https://github.com/cyntra360hub/aiops-wrap) for
config file / environment-variable options (useful if you'd rather set
`AIOPS_KEY_ID`/`AIOPS_SECRET` via your secrets manager than `aiops join`).
