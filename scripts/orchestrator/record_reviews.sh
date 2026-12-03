#!/bin/sh
# Orchestrator: after a module batch's reviews + confirmation PASS, re-gate each lesson and record review evidence.
# usage: record_reviews.sh BATCH LESSON...   (reports docs/agent-reports/BATCH-{educational-review,technical-qa,confirmation}.md)
set -e
B=$1; shift
for id in "$@"; do
  r=$(scripts/orchestrator/gate.sh "$id"); echo "$r"
  case "$r" in *PASS*) ;; *) echo "STOP: $id failed the gate"; exit 1;; esac
  d=$(date -u +%F)
  .venv/bin/python scripts/orchestrator/manifest_sync.py set "$id" qa_passed \
    "evidence.educational_review={reviewer: 'ai:educational-reviewer', date: '$d', result: pass, report: 'docs/agent-reports/$B-educational-review.md + docs/agent-reports/$B-confirmation.md'}" \
    "evidence.technical_qa={reviewer: 'ai:technical-qa', date: '$d', result: pass, report: 'docs/agent-reports/$B-technical-qa.md + docs/agent-reports/$B-confirmation.md'}" >/dev/null
  echo "$id qa_passed"
done
