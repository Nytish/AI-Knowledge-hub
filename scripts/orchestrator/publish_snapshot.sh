#!/usr/bin/env bash
# Publish the current `main` as ONE new commit on the public line, without internal working files
# (owner decision 2026-12-03, D-074). The public repository never receives the private history.
# usage: scripts/orchestrator/publish_snapshot.sh PUBLIC_CLONE_DIR "commit message"
#   PUBLIC_CLONE_DIR: a clone of the public GitHub repository (its own history only).
# It replaces the clone's files with `git archive main`, removes the excluded paths, runs the privacy and secret
# checks, and commits. Pushing is a separate, deliberate step: git -C PUBLIC_CLONE_DIR push origin main
set -euo pipefail
SRC="$(cd "$(dirname "$0")/../.." && pwd)"
DEST="$1"; MSG="$2"
EXCLUDE=(MASTER_PROMPT.md MASTER_PROMPT_V3_AUTONOMOUS.md CLAUDE.md docs/agent-reports)
test -d "$DEST/.git" || { echo "not a git clone: $DEST" >&2; exit 1; }
( cd "$DEST" && git rm -rq --ignore-unmatch . >/dev/null && find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} + )
git -C "$SRC" archive main | tar -x -C "$DEST"
for p in "${EXCLUDE[@]}"; do rm -rf "${DEST:?}/$p"; done
test ! -e "$DEST/docs/inputs" || { echo "private plan present: abort" >&2; exit 1; }
git -C "$DEST" add -A
# Run the privacy (with the local denylist, copied in temporarily; .private/ is git-ignored) and secret checks.
mkdir -p "$DEST/.private" && cp "$SRC/.private/denylist.txt" "$DEST/.private/denylist.txt"
trap 'rm -rf "${DEST:?}/.private"' EXIT
KB_ROOT="$DEST" PYTHONPATH="$SRC/tools" "$SRC/.venv/bin/python" -m kb privacy-check
KB_ROOT="$DEST" PYTHONPATH="$SRC/tools" "$SRC/.venv/bin/python" -m kb scan-secrets
if git -C "$DEST" ls-files | grep -qE '^(\.private|docs/inputs|review-archives)/'; then echo "private path staged: abort" >&2; exit 1; fi
git -C "$DEST" commit -q -m "$MSG"
git -C "$DEST" log --oneline -1
