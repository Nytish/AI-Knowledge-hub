# P1-AUD-A -- Independent QA / security acceptance audit of the Phase 1 content engine

Date: 2026-11-19. Auditor: independent subagent (did not build the engine). Scope: read-only in the real repo; all fault
injection done in a copy. **This report is evidence, not owner acceptance (D-027).**

Setup. `rsync` is not installed, so the copy was made with the equivalent `tar --exclude=./.git --exclude=./.venv
--exclude=./docs/inputs --exclude=./.private --exclude=./review-archives` into
`/tmp/claude-0/-home-user/0a1d63c4-2c04-5e0b-a051-abca21c13600/scratchpad/audA/repo`, then `git init`, `git add -A`,
commit (copy only). Tool: `PYTHONPATH=tools /home/user/free-ai-ml-knowledge-base/.venv/bin/python -m kb <cmd>`.
Copy baseline: `kb validate-all` -> 6 reports PASS, privacy check `PASS (0 errors, 1 warnings)` (`no-denylist`, expected).

## 1. The five defects the P1-17 review found mishandled

| # | Original defect / scenario | Fix (file:function) | Regression test(s) | Result | Re-injection in copy (original scenario) -> output now |
|---|---|---|---|---|---|
| 1 | `git add -f review-archives/r.md`, `kb privacy-check` passed | `tools/kb/security.py`: `PRIVATE_PATHS = ("docs/inputs/", "review-archives/", ".private/")` used by `privacy_check` | `tests/test_security.py::test_privacy_other_private_paths[review-archives/r.md]` | pass | `mkdir review-archives; echo x > review-archives/r.md; git add -f ...; kb privacy-check` -> rc=1, `ERROR private-tracked review-archives/r.md: private file is tracked or staged`, `OVERALL: FAIL` |
| 2 | `git add -f .private/<file>`, privacy-check passed | same as 1 | `tests/test_security.py::test_privacy_other_private_paths[.private/notes.md]` | pass | same steps for `.private/r.md` -> rc=1, `ERROR private-tracked .private/r.md`, `OVERALL: FAIL` |
| 3 | empty `curriculum/manifest.yaml` -> Python traceback | `tools/kb/cli.py:main` wraps `_dispatch` and catches `yaml.YAMLError, OSError, KeyError, TypeError, AttributeError` -> `ERROR input-error`, rc 1; manifest loader raises `TypeError "... is empty or not a mapping"` | `tests/test_cli_and_changed.py::test_cli_empty_manifest_fails_cleanly` (validate-curriculum only) | pass | `: > curriculum/manifest.yaml`, then validate-curriculum, validate-all, status-report, test-exercises M01-L01, run-lessons --all, check-transitions --base HEAD, changed --base HEAD: every one rc=1, `ERROR input-error TypeError: curriculum/manifest.yaml is empty or not a mapping`, `OVERALL: FAIL`, no traceback. Extra fuzz (`[]`, `a: 1`, `modules: 5`, `lessons: [1, 2]`, `{{`): all rc=1 `input-error` (KeyError/TypeError/ParserError), no traceback |
| 4 | brief with invalid YAML front matter -> `yaml ParserError` traceback | `tools/kb/common.py:split_front_matter` catches `yaml.YAMLError` and returns `None` -> `validate_brief` reports `front-matter`; `cli.main` catch-all is the second line of defence | `tests/test_lessons.py::test_broken_front_matter_reported_not_crash` (unit, calls `validate_brief` directly, not the CLI) | pass | pilot brief line 2 changed to `lesson_id: [unclosed`: `kb validate-lessons`, `validate-lessons M01-L01`, `validate-all` -> rc=1, `ERROR front-matter .../brief.md: missing or invalid YAML front matter`. Garbage front matter (`: : :` + tab) -> same, rc=1. `hash-lesson` rc=0 (brief is excluded from the hash by design) |
| 5 | pilot brief planned a challenge whose starter cell crashes (TypeError); engine rejects it as `cell-error` | Design kept (`tools/kb/notebooks.py:test_exercises` rejects any non-check cell that errors on the starter); brief fixed: `exercise_plan.challenge` now says the crashing line is shown **as a comment** plus `summary = ...` | No test exercises `test_exercises`' starter `cell-error` path directly; nearest is `tests/test_notebooks.py::test_run_notebook_reports_errors` (`run_notebook` cell-error, fixture). Brief: `test_lessons.py::test_real_pilot_brief_valid` (static only; cannot detect this design issue) | pass | Brief line 35 now: "The starter shows (as a comment) a scorecard line that would crash with TypeError ... plus summary = ... to complete." Toy lesson (fixture notebook reduced to setup `runs = 45`, starter, check `assert summary == "Runs: 45"` + `isinstance(runs, int)`; solution `summary = 'Runs: ' + str(runs)`) placed at the M01-L01 path **in the copy only**, `kb test-exercises M01-L01`: (a) starter `summary = "Runs: " + runs` -> rc=1 `ERROR cell-error ...#cell2: non-check cell fails on starter code: TypeError: can only concatenate str (not "int") to str`; (b) starter `# summary = "Runs: " + runs   # this line crashes ...` + `summary = ...` -> rc=0 `result: PASS (0 errors, 0 warnings)`, `exercises_tested: 1`. Toy files then deleted |

Verdict: all five now behave correctly. Test coverage of 3 and 4 is narrow (one command / unit level); 5 has no direct
test of the starter-crash rejection in `test_exercises`.

## 2. Test audit

Command (copy): `/home/user/free-ai-ml-knowledge-base/.venv/bin/python -m pytest -p no:cacheprovider -rs` ->
**`117 passed in 11.09s`** (0 skipped: a Jupyter kernel is available). Collection: `pytest --collect-only -q` ->

| File | Tests | Classification |
|---|---|---|
| test_cli_and_changed.py | 7 | 3 unit on **real manifest** (`test_plan_*`, pure `plan()`); integration/CLI: `test_cli_validate_all_passes` (**whole real repo**, incl. secret scan + privacy check), `test_cli_status_report` (real manifest), `test_cli_empty_manifest_fails_cleanly` (tmp), `test_cli_strict_transitions_fail_without_base` (git subprocess on **real repo**, bogus ref only) |
| test_curriculum.py | 19 | 17 unit on in-memory mini manifest; 2 on **real manifest + catalogue** (`test_real_manifest_is_valid`, `test_real_manifest_counts_match_plan`) |
| test_lessons.py | 24 | unit on the toy fixture lesson (quiz predict-output snippets run in a `python -I` subprocess, not Jupyter); `test_real_pilot_brief_valid` reads the **real pilot brief** |
| test_notebooks.py | 12 | 7 static (`test_template_notebook_valid` reads **real template**); 5 notebook-execution (below) |
| test_resources.py | 20 | unit (7 parametrised `test_classify`; network mocked with monkeypatch); `test_real_catalogue_valid`, `test_unknown_lesson_reference` use **real catalogue/manifest** |
| test_security.py | 16 | privacy-security: 5 `test_secret_patterns`, 3 `test_placeholders_not_flagged`, `test_repository_has_no_secrets` (**real repo** scan), 7 privacy tests in throw-away `git init` tmp repos (git subprocess) |
| test_status.py | 19 | unit (10 parametrised transitions) and status/evidence/hash tests on fixture + mini manifest |

Tests that start a real Jupyter kernel (all `@needs_kernel`, `tests/test_notebooks.py`):
`test_exercise_checks_fail_on_starter_and_pass_on_solution`, `test_weak_check_detected`, `test_wrong_solution_detected`,
`test_run_notebook_reports_errors` -> toy fixture `tests/fixtures/sample-lesson/notebook.ipynb` (tmp copy);
`test_template_exercise_machinery` -> `templates/notebook.ipynb` + `templates/exercises.yaml`.
**None executes a real lesson notebook: none exists** (`find content -name '*.ipynb' | wc -l` -> 0; only `brief.md` +
`content/README.md` under content/). `kb run-lessons --all` -> `INFO nothing-to-run all: no lesson notebooks to run`,
`OVERALL: PASS`. **That PASS says nothing about whether future lesson notebooks will run; it is vacuous today.**

Significant untested behaviours: the GitHub Actions workflows themselves (never run; no remote); base-ref selection
step in `validate.yml`; `--check-urls` against the real network (only mocked); Colab runtime and Colab badge links
(badge-to-repo check is skipped while `kb.yaml` repository contains `OWNER`, `tools/kb/notebooks.py` line 66);
`changed.changed_files` git-diff path (only `plan()` is tested); `check-transitions` against a real base with real
status changes (only a nonexistent ref); `run-lessons --base` with changed lessons; large/slow notebooks and the
`notebook_timeout_seconds` timeout; `test_exercises` starter-crash `cell-error`; CLI-level broken front matter; the
real local denylist path (only synthetic denylists in tmp repos); SVG and other non-listed file types in scans.

## 3. Privacy and repository safety (real repo, read-only)

- `git ls-files --cached docs/inputs | wc -l` -> `0`. `git diff --cached --name-only | grep BUILD_PLAN` -> only
  `docs/public/BUILD_PLAN.public.md` (the intended public copy). Staged entries under docs/inputs, .private,
  review-archives: `0`. No commits exist yet (`git rev-parse HEAD` fails), so no history to leak.
- `sha256sum docs/inputs/BUILD_PLAN.md` -> `a1956d798b98a0eee7b33a5c6137b269fd0d7860ce1ac7e0703b928f0953575b` (matches expected; unchanged).
- `git check-ignore -v`: `.gitignore:2:docs/inputs/`, `.gitignore:4:.private/`, `.gitignore:3:review-archives/`, `.gitignore:9:.venv/` -- all ignored.
- Staged-blob scan: all 102 index entries read with `git show :<path>` (0 binary), checked with the engine's
  `SECRET_PATTERNS` and `EMAIL_RE`: **0 secret hits; 2 e-mail-like strings, both in `tests/test_security.py`, both on the
  allow-list (example/noreply test data); 0 non-allow-listed addresses.**
- `kb scan-secrets` -> `files_scanned: 101`, `PASS (0 errors, 0 warnings)`, rc 0. `kb privacy-check` ->
  `denylist_terms: 2, public_files_checked: 101`, `PASS (0 errors, 0 warnings)`, rc 0. The one tracked file not
  scanned by either: `tests/fixtures/sample-lesson/plus.svg` (`.svg` is not in `TEXT_SUFFIXES`).
- Where checks run: in GitHub Actions (`validate.yml` -> `kb validate-all`) secret patterns, e-mail detection,
  private-path tracked/ignored checks all run. The personal-term **denylist is local-only by design (D-024)**: in CI
  `.private/denylist.txt` is absent, so that check degrades to `WARNING no-denylist` (not a failure). Names/employers
  therefore are only caught by a local `kb privacy-check` before commit; there is no pre-commit hook installed
  (`.git/hooks` has only samples), so this depends on discipline.
- Gaps found by injection in the copy: force-tracked `content/.private/n.md` -> `OVERALL: PASS` (prefix match only
  catches top-level private dirs, while `.gitignore` `.private/` ignores any depth); a staged `content/x.svg` containing
  an e-mail address -> `OVERALL: PASS`.

## 4. Repository hygiene

- `git status --porcelain`: 102 staged (94 `A `, 8 `AM`), 8 unstaged modifications (CLAUDE.md, README.md,
  docs/ARCHITECTURE.md, docs/CONTEXT_HANDOFF.md, docs/DECISIONS.md, docs/PROGRESS.md, docs/TASK_BOARD.md,
  docs/phase0/00-PHASE0-REPORT.md -- the D-027 governance edits, intentionally unstaged), 0 untracked before this
  report (this file is now the only untracked file).
- Staged by top level: docs 27, tests 15, tools 11, templates 11, schemas 8, .github 7, .claude 5, content 2, and 1
  each: .gitignore, CLAUDE.md, CODE_OF_CONDUCT.md, CONTRIBUTING.md, LICENSE, LICENSE-CONTENT, MASTER_PROMPT.md,
  Makefile, NOTICE.md, README.md, SECURITY.md, curriculum, kb.yaml, pyproject.toml, requirements-dev.txt, resources.
- Ignored private/local dirs present: `.private/`, `docs/inputs/`, `review-archives/`, `.venv/`, `.pytest_cache/`.
- Licences: `LICENSE` = MIT, copyright line `Copyright (c) 2026 Free AI/ML Knowledge Base contributors`, all three
  canonical MIT clauses present. `LICENSE-CONTENT` sha256 `cde7883b...a54966` **identical** to the fetched SPDX
  `CC-BY-SA-4.0.txt` (170 lines each): full legal code.
- Placeholders still present (non-template, tracked): `.github/ISSUE_TEMPLATE/config.yml` lines 1, 6, 9
  (`OWNER/REPO` in discussion and security-advisory URLs); `kb.yaml` line 4 `repository: OWNER/free-ai-ml-knowledge-base`
  (disables the Colab-badge target check). Tracked in TASK_BOARD P1-16. `TBD-brief` in
  docs/phase0/02-traceability-matrix.md is intentional. No `{{`/TODO in content/.
- CODEOWNERS: **absent**. Branch protection: cannot exist (no remote: `git remote -v` empty).
- Actions `uses:` (both workflows): `actions/checkout@v4`, `actions/setup-python@v5`, `actions/upload-artifact@v4`
  (scheduled) -- **tag-pinned, not SHA-pinned** (acknowledged in validate.yml header, P1-16). Positives:
  `permissions: contents: read`, `persist-credentials: false`, no secrets used, `timeout-minutes: 30`, Python deps
  pinned with `==` in requirements-dev.txt (not hash-pinned).

## Findings

| ID | Sev | Problem | Fix |
|---|---|---|---|
| A-01 | Med | Actions pinned to tags (`@v4`, `@v5`), not commit SHAs | Pin to full SHAs before public push (P1-16) |
| A-02 | Med | `OWNER` placeholders in kb.yaml and issue config; Colab-badge target check silently skipped while present | Replace when repo exists; make validate-all warn while `OWNER` remains |
| A-03 | Med | Denylist check is local-only and there is no pre-commit hook; CI only warns `no-denylist` | Add an optional pre-commit hook / `make` gate running `kb privacy-check`; keep D-024 |
| A-04 | Low | Force-tracked nested `*/.private/` (or nested `docs/inputs/`) passes privacy-check | Match private dirs at any depth (path component test), add test |
| A-05 | Low | `.svg` (and other unlisted types) skipped by secret/e-mail/denylist scans; lesson diagrams will be SVG | Add `.svg`, `.xml` to `TEXT_SUFFIXES` |
| A-06 | Low | No test of `test_exercises` starter `cell-error`; broken-front-matter and empty-manifest tests cover one entry point each | Add fixture tests: crashing starter -> `cell-error`; CLI `validate-all` with broken brief |
| A-07 | Low | Untested: `changed_files`, check-transitions vs real base, run-lessons with changed lessons, timeouts, live URL checks, workflows | Add git-fixture tests for changed/transitions; first real CI run before Milestone 2 |
| A-08 | Low | `front-matter` error hides the YAML parser message; `input-error` messages are terse (`KeyError: 'modules'`) | Include parser line/column; schema-validate manifest before key access |
| A-09 | Low | No CODEOWNERS; requirements not hash-pinned | Add CODEOWNERS when repo exists; consider `--require-hashes` |
| A-10 | Info | `run-lessons --all` PASS is vacuous (0 notebooks) | Treat as no evidence until real lessons exist |

## Limitations

No GitHub remote, so workflows, branch protection, Colab and fork-PR behaviour were not observed. `--check-urls`
was not run. Private files were not opened; the denylist was exercised only via `kb privacy-check` (counts only).
At the start one `pytest` run executed in the real repo by mistake (copy creation had failed: no `rsync`); it passed
and only wrote ignored caches (`__pycache__`, `.pytest_cache`); the index was unaffected. Final check:
`git -C /home/user/free-ai-ml-knowledge-base write-tree` -> `c5488b156f12289fd0c391f7f45e2d679e84f30b` (unchanged).
