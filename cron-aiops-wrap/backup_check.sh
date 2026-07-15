#!/usr/bin/env bash
# A trivial, self-contained example script — checks that a backup file
# exists and was modified within the last 26 hours. Nothing about this
# script is aware of AiOps Enabler; see README.md for how `aiops wrap`
# instruments it with zero changes.
set -euo pipefail

BACKUP_FILE="${BACKUP_FILE:-/var/backups/nightly.tar.gz}"
MAX_AGE_HOURS="${MAX_AGE_HOURS:-26}"

if [[ ! -f "$BACKUP_FILE" ]]; then
  echo "FAIL: backup file not found: $BACKUP_FILE" >&2
  exit 1
fi

age_seconds=$(( $(date +%s) - $(date -r "$BACKUP_FILE" +%s) ))
max_age_seconds=$(( MAX_AGE_HOURS * 3600 ))

if (( age_seconds > max_age_seconds )); then
  echo "FAIL: backup is stale (${age_seconds}s old, max ${max_age_seconds}s): $BACKUP_FILE" >&2
  exit 1
fi

echo "OK: backup is fresh (${age_seconds}s old): $BACKUP_FILE"
