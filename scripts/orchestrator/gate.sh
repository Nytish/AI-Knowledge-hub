#!/bin/sh
# Orchestrator: re-run the automated gate for lesson ids; on success record drafted + checks_passed with the hash.
set -e
for id in "$@"; do
  path=$(.venv/bin/python -c "import yaml,sys;m=yaml.safe_load(open('curriculum/manifest.yaml'));print([l['path'] for x in m['modules'] for l in x['lessons'] if l['id']=='$id'][0])")
  ok=1
  PYTHONPATH=tools .venv/bin/python -m kb validate-lessons "$id" >/tmp/claude-0/gate.$id.log 2>&1 || ok=0
  PYTHONPATH=tools .venv/bin/python -m kb validate-notebooks "$path/notebook.ipynb" --execute >>/tmp/claude-0/gate.$id.log 2>&1 || ok=0
  PYTHONPATH=tools .venv/bin/python -m kb test-exercises "$id" >>/tmp/claude-0/gate.$id.log 2>&1 || ok=0
  if [ $ok = 1 ]; then
    h=$(PYTHONPATH=tools .venv/bin/python -m kb hash-lesson "$id")
    .venv/bin/python scripts/orchestrator/manifest_sync.py set "$id" checks_passed 'authoring.drafted_by=ai:lesson-writer' \
      "evidence.automated_checks={date: '$(date -u +%F)', result: pass, command: 'orchestrator gate: kb validate-lessons; kb validate-notebooks --execute; kb test-exercises -- hash ${h%${h#????????}}'}" >/dev/null
    echo "$id PASS ${h%${h#????????}}"
  else
    echo "$id FAIL (see /tmp/claude-0/gate.$id.log)"; grep -E "^ERROR" /tmp/claude-0/gate.$id.log | head -5
  fi
done
