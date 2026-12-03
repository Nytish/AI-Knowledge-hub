# Phase 1 acceptance report -- content-production engine

Date: 2026-11-19 · Prepared by: Chief Orchestrator, with two independent auditor agents that did not build the engine.
Evidence: `docs/phase1/audit/A-qa-security-audit.md` (QA, tests, privacy, hygiene) and
`docs/phase1/audit/B-curriculum-resources-wording-audit.md` (curriculum, resources, wording). Earlier review:
`docs/agent-reports/P1-17-independent-review.md`.

**Recommendation: ACCEPT WITH CONDITIONS** (section 11). Nothing in this report is an acceptance. Only the Project
Owner can accept Phase 0, accept Phase 1, approve the pilot brief or authorise Milestone 2.

---

## 1. Executive summary

- **Governance status (corrected, D-027):**
  - Phase 0: completed, **awaiting explicit owner acceptance**.
  - Phase 1: implementation completed, **awaiting owner acceptance**.
  - Pilot brief M01-L01: **awaiting owner approval**.
  - Milestone 2: **not authorised**.
- **Why the correction:** D-014 had recorded Phase 0 as approved under the owner's conditional instruction ("if all
  checks pass, consider Phase 0 approved"). The owner has since asked that passing checks never be treated as
  acceptance. D-014 stays in the log as history, and D-027 corrects it.
- **What Phase 1 delivered:**
  - a working, tested content engine (manifest, 7 schemas, 11 templates, the `kb` validation toolkit, 117 tests);
  - CI workflow files;
  - an AI-drafting skill and agent definitions;
  - contributor and governance docs;
  - a 21-entry resource catalogue;
  - a pilot lesson brief.
- **Scope:** no lesson, lesson notebook or website was produced, and nothing was committed, pushed or published.
- **Independent audit results:**
  - All five defects the first review missed are now caught or handled safely.
  - Curriculum counts verified by an independent script: 10 modules, 58 lessons, 61 outcomes, 66 prerequisite
    links, no cycles, 8 projects.
  - Private plan untracked and unchanged; 0 secrets in staged content.
  - One High finding: the catalogue label `verified` overstates a check that only confirmed licences in source
    repositories, not the live pages. Several Medium issues remain, on prerequisites, the no-account path and
    pre-publication hardening.
- **Engine status vs content status:** the engine is sound. Content quality cannot be established until the first
  real lesson goes through the pipeline.

## 2. Requirements versus delivered implementation

| Phase 1 requirement (owner message) | Delivered | Evidence | Gap |
|---|---|---|---|
| Repository structure and licence files | Layout per ARCHITECTURE s6; `LICENSE` (MIT); `LICENSE-CONTENT` (full CC BY-SA 4.0, byte-identical to SPDX text); `NOTICE.md`; `.gitignore` | Audit A s4 | CODEOWNERS absent; `OWNER` placeholders |
| Curriculum YAML manifest and schemas | `curriculum/manifest.yaml`; 7 JSON Schemas | Audit B s1; `kb validate-curriculum` PASS | Prerequisite refinements (s5) |
| Standard lesson and notebook templates | 11 templates (brief, lesson, notebook, quiz, exercises, project brief/rubric, 2 reviews, release, beta form) | `kb validate-templates` PASS; `test_template_exercise_machinery` | -- |
| Exercise and assessment conventions | Tagged starter/check cells + `exercises.yaml` solutions; 5-question quiz; predict-output answers executed | tests/test_notebooks.py, test_lessons.py | Module pre/post assessment only planned (`assessment.status: planned`) |
| Free learning-resource catalogue | 21 entries (12 licence confirmed in source repositories, 9 unverified) | Audit B s3 | **No live URL fetched** (F-01 High) |
| Python validation tools with automated tests | `tools/kb` (16 commands); 117 tests pass | s3 below | Coverage gaps listed in s3 |
| Lesson-writer agent/skill instructions | `.claude/skills/lesson-writer/SKILL.md`; 4 agents | files present | Skill not yet loaded in a fresh session (P1-21) |
| GitHub Actions workflows | `validate.yml` (PR changed-file), `scheduled-full.yml` (weekly) | YAML parses; same commands pass locally | Never run on GitHub; tag-pinned |
| Contributor documentation | CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, MAINTENANCE, AUTHORING_GUIDE, issue/PR templates | files present | D-023 targets need owner confirmation |
| Complete pilot lesson brief | M01-L01 brief, schema-valid, 13 sections, Python claims executed | `test_real_pilot_brief_valid`; P1-17 review | Open questions for the owner (brief s12) |
| Validate IDs, mappings, prerequisites | Validator + independent script | Audit B s1 | -- |
| Verify resource and dataset licences | Licences confirmed from source-repository licence files | Audit B s3 | Live access/URLs unconfirmed |
| Zero mandatory paid services/APIs | Template, skill, guide and validator rules; brief uses standard library | NOTICE, AUTHORING_GUIDE | Colab needs a Google account (F-06) |
| Repo as canonical source; durable context | CLAUDE.md, TASK_BOARD, PROGRESS, CONTEXT_HANDOFF updated | files | -- |

## 3. Test evidence

- **Command** (from the repository root): `.venv/bin/python -m pytest`
- **Result:** `117 passed in 9.15s` (orchestrator run). The independent re-run in a clean copy gave `117 passed in
  11.09s`, 0 skipped, with a Jupyter kernel available.
- **Other checks:**

  | Command | Result |
  |---|---|
  | `make validate` (= `kb validate-all`) | `OVERALL: PASS` (0 errors, 0 warnings in each of 6 reports) |
  | `kb run-lessons --all` | `OVERALL: PASS` with "no lesson notebooks to run" |

  **This PASS is vacuous.** No lesson notebook exists yet, so it says nothing about whether future lesson notebooks
  will execute or whether their exercises are sound.

| Test file | Tests | Main kind |
|---|---|---|
| tests/test_curriculum.py | 19 | unit (mini manifest); 2 on the real manifest/catalogue |
| tests/test_status.py | 19 | unit (transitions, evidence, hashing on the toy fixture) |
| tests/test_lessons.py | 24 | unit on the toy fixture; 1 on the real pilot brief |
| tests/test_notebooks.py | 12 | 7 static, 5 notebook execution |
| tests/test_resources.py | 20 | unit with mocked network; 2 on the real catalogue/manifest |
| tests/test_security.py | 16 | privacy/security (7 in throw-away git repositories) |
| tests/test_cli_and_changed.py | 7 | CLI integration and changed-file planning |
| **Total** | **117** | |

**By kind:**

| Kind | Count | What it means |
|---|---|---|
| Unit | 82 | |
| Integration | 13 | CLI, or reads the real manifest, catalogue, pilot brief or templates |
| Notebook execution | 5 | starts a real Jupyter kernel |
| Privacy/security | 17 | the 16 in `test_security.py` plus the secret-in-notebook test |

**Tests that execute real notebooks.** All five run the toy fixture `tests/fixtures/sample-lesson/notebook.ipynb`
except `test_template_exercise_machinery`, which runs `templates/notebook.ipynb`:
- `test_exercise_checks_fail_on_starter_and_pass_on_solution`
- `test_weak_check_detected`
- `test_wrong_solution_detected`
- `test_run_notebook_reports_errors`
- `test_template_exercise_machinery`

**No test executes a real lesson notebook; none exists.**

**Fixture-only tests:** everything under `tests/fixtures/sample-lesson/`, which is a toy "lesson" that is never
published, and the in-memory mini manifest.

**Significant behaviours not covered (Audit A s2):**
- the GitHub Actions workflows themselves, and their base-ref selection;
- `--check-urls` against the real network (only mocked);
- Colab and the Colab-badge target check, which is skipped while `kb.yaml` still contains `OWNER`;
- the `changed_files` git-diff path;
- `check-transitions` against a real base with real status changes;
- `run-lessons --base` with changed lessons;
- notebook timeouts and large notebooks;
- the starter-crash `cell-error` path in `test_exercises` (verified by injection, but no regression test);
- the CLI path for broken front matter;
- the real local denylist (only synthetic denylists are tested);
- `.svg` files in secret and privacy scans.

## 4. Defects and remediation

### 4.1 The five defects missed by the first independent review (P1-17)
Re-injected by Audit A in a clean copy of the repository, using the original scenario each time:

| # | Original defect | Original failure scenario | Fix implemented | Regression test | Test result | Re-injection now | Evidence |
|---|---|---|---|---|---|---|---|
| 1 | Private folder not protected | `git add -f review-archives/r.md`, then `kb privacy-check` passed | `tools/kb/security.py`: `PRIVATE_PATHS` adds `review-archives/` | `test_security.py::test_privacy_other_private_paths[review-archives/r.md]` | pass | rc=1, `ERROR private-tracked`, `OVERALL: FAIL` | Audit A s1 |
| 2 | Private folder not protected | `git add -f .private/<file>`, then privacy-check passed | same, adds `.private/` | `...[.private/notes.md]` | pass | rc=1, `ERROR private-tracked` | Audit A s1 |
| 3 | Crash on empty manifest | empty `curriculum/manifest.yaml` gave a Python traceback | `tools/kb/cli.py`: `main` wraps `_dispatch` and reports `input-error`; `_manifest` rejects a non-mapping | `test_cli_and_changed.py::test_cli_empty_manifest_fails_cleanly` | pass | 7 commands each rc=1 with a clean `input-error`, no traceback; 5 more malformed manifests also clean | Audit A s1 |
| 4 | Crash on broken front matter | invalid YAML front matter in a brief gave a `ParserError` traceback | `tools/kb/common.py`: `split_front_matter` catches `yaml.YAMLError` and the brief reports `front-matter`; the CLI catch-all is a second guard | `test_lessons.py::test_broken_front_matter_reported_not_crash` (unit) | pass | `validate-lessons`, `validate-all`: rc=1, `ERROR front-matter` | Audit A s1 |
| 5 | Pilot design conflict | the brief planned a challenge whose starter cell crashes; the engine rejects that (`cell-error`) | Engine behaviour kept by design. The brief now shows the broken line *as a comment* plus `summary = ...` | none direct (gap A-06); brief covered statically by `test_real_pilot_brief_valid` | pass | crashing starter still rejected; the corrected pattern passes `kb test-exercises` on a toy notebook | Audit A s1; brief `exercise_plan.challenge` |

**Residual from these fixes:** two new Low gaps found by injection.
- A-04: a force-tracked file in a *nested* `.private/` folder passes the privacy check.
- A-05: `.svg` files are not scanned.

### 4.2 Disposition of every P1-17 finding

| ID | Sev | Finding | Disposition |
|---|---|---|---|
| F1 | Med | Lesson files accepted before the brief is approved | **Fixed**: `premature-content` error; test `test_lesson_files_before_drafting_rejected` |
| F2 | Med | `make validate` runs quiz code | **Fixed (mitigated)**: `KB_NO_EXEC=1` and `make validate-safe`; test `test_no_exec_mode_skips_quiz_code`. *Accepted residual:* CI runs it in an isolated, read-only, secret-free runner |
| F3 | Med | Only `docs/inputs/` protected | **Fixed** (see 4.1 #1-2). Nested folders deferred as A-04 |
| F4 | Med | Owner approval has no identity; no CODEOWNERS | **Partly fixed**: `by: project-owner` is required for brief approval, owner review and release (test `test_owner_identity_required`). **Deferred:** the role string is not proof of identity; real enforcement needs CODEOWNERS and branch protection once the repository exists (P1-23) |
| F5 | Med | Pilot challenge needs a crashing starter | **Fixed in the brief** (4.1 #5) |
| F6 | Med | Brief understated the Colab account requirement | **Fixed**: the brief says running in Colab needs a Google account |
| F7 | Med | No way to run code without an account or an install | **Accepted as an open owner decision**: brief risk 6; options evaluated in Milestone 3 |
| F8 | Low | Objective 1 and `bool` not assessed | **Fixed**: name-tag quiz question; `bool` added to the warm-up |
| F9 | Low | `//` wording imprecise | **Fixed** |
| F10 | Low | PY4E URL is the site root | **Deferred**: P1-18 (browser check); stays link-only |
| F11 | Low | Crashes on malformed input | **Fixed** (4.1 #3-4) |
| F12 | Low | git errors fail open | **Fixed**: clear `SystemExit` for a bad base; `check-transitions --strict` used in PR CI; test `test_cli_strict_transitions_fail_without_base` |
| F13 | Low | Timeout comment said "per notebook" | **Fixed**: `kb.yaml` now says per cell |
| F14 | Low | Content hash ignored diagrams | **Fixed**: hashes all lesson files except the brief; test `test_hash_covers_diagrams` |
| F15 | Low | Makefile phantom targets | **Fixed** (no automated test) |
| F16 | Low | Push base was only `HEAD~1` | **Fixed**: uses `github.event.before`. Untested until CI runs |
| F17 | Low | ARCHITECTURE drifted from the code | **Fixed** |
| F18 | Low | Objectives not compared with the brief; uncovered quiz objective only a warning | **Fixed**: `objectives-mismatch`, `quiz-objective` are errors; 2 tests |
| F19 | Low | Task marked done before its evidence existed | **Accepted with rationale**: process failure acknowledged. The D-027 rule (evidence first, explicit owner acceptance) addresses it |
| F20 | Low | Denylist coverage unconfirmed | **Deferred to the owner** (P1-22) |

### 4.3 New findings from this acceptance audit

| ID | Sev | Finding | Proposed disposition |
|---|---|---|---|
| B F-01 | **High** | 12 catalogue entries are labelled `verified`, but only licence files in source repositories were read; no live URL was fetched | **Condition C2** |
| B F-02 | Med | PY4E: URL is the site root; `requires_account` never observed; note says "pending owner decision" unnecessarily | Condition C2 (field changes in Audit B s3) |
| B F-03 / F-04 / F-05 / F-07 | Med/Low | Prerequisites: 16 edges encode teaching order rather than dependency; lessons nothing depends on; local models placed last in M06; metrics placed after the classifiers | Owner decision before the affected modules' briefs (deferred, D-list) |
| B F-06 | Med | Colab (needs an account, unverified) attached to M00-L01 | Condition C3 |
| B F-08 / F-09 | Low | `last_checked` semantics unclear; Palmer Penguins (CC0) `reuse` wording | With C2 |
| B F-10 / F-11 | Low | PROJECT_VISION says "pending Q1"; capstone title and public-demo wording | Small doc fixes; capstone demo policy is an owner decision (D-006 says optional) |
| B F-12 / F-13 | Low/Info | Benchmark-institution wording; MASTER_PROMPT references | Pre-publication (s7) |
| A-01 / A-02 / A-09 | Med/Low | Actions not SHA-pinned; `OWNER` placeholders; no CODEOWNERS; dependencies not hash-pinned | Pre-publication (P1-16, P1-23) |
| A-03 | Med | The denylist check is local-only and there is no pre-commit hook | Condition C4 (optional hook) plus the owner release procedure (s6) |
| A-04 / A-05 / A-06 | Low | Nested private folders; `.svg` not scanned; no regression test for a crashing starter | Condition C4 |
| A-07 / A-08 | Low | Untested git paths and timeouts; terse error messages | Deferred; first real CI run |

## 5. Curriculum integrity
Independent script (Audit B, not using `tools/kb`), confirmed by `kb validate-curriculum`:

| Check | Result |
|---|---|
| Modules | **10** (M00 M01 M02 M03 M04 M05 M05B M06 M07 CX) |
| Lesson IDs | **58**, all unique; per-module counts equal the plan's 5/8/6/7/7/6/4/7/4/4 |
| Outcomes | **61**, all defined and each covered by at least one lesson (29 benchmark-origin, 32 extension) |
| Prerequisite links | **66** (plus 1 recommended link: M01-L01 -> M00-L01) |
| Cycles | **None** (Kahn sort of all 58 lessons, plus a DFS) |
| Projects | **8** = 3 guided + 5 portfolio |

| Tier | Project | Module | Title | Prerequisite lesson |
|---|---|---|---|---|
| guided | PRJ-M01 | M01 | Expense tracker CLI | M01-L08 |
| guided | PRJ-M02 | M02 | Clean a real public dataset (e.g. data.gov.in) | M02-L06 |
| guided | PRJ-M03 | M03 | Exploratory analysis report | M03-L07 |
| portfolio | PRJ-M04 | M04 | House-price or loan-default model | M04-L07 |
| portfolio | PRJ-M05 | M05 | Customer segmentation | M05-L06 |
| portfolio | PRJ-M05B | M05B | Digit classifier | M05B-L04 |
| portfolio | PRJ-M06 | M06 | RAG chatbot over a free textbook | M06-L07 |
| portfolio | PRJ-M07 | M07 | End-to-end project with demo (capstone) | M07-L04 |

**Is Git available before the capstone? Yes.**
- CX-L01 (Git and GitHub) depends only on M00-L01, so learners can take it from the start.
- It is a hard prerequisite of M07-L03 (portfolio) and M07-L04 (deploy).
- CX-L02 (README) is a hard prerequisite of M07-L03.
- Recommendation: also list CX-L01 as *recommended* for M07-L01.

**Are the prerequisites sensible?**
- 49 sensible, 16 questionable, 1 not needed (M05-L05 K-means does not need tuning).
- The questionable ones come from strict linear chains inside modules, which encode teaching order rather than real
  dependency.
- Maths links are present: derivatives -> gradient descent; probability -> statistics and logistic regression;
  vectors -> NumPy and neural networks.
- Recommended edits (owner decision; none applied):
  - relax the chain edges listed in Audit B s2;
  - add M02-L01 -> M01-L08, M02-L02 -> M01-L07, CX-L03 -> M02-L06 and CX-L04 -> M01-L08;
  - make M06-L07 (local models) depend only on M06-L01, because the plan relies on it if free APIs disappear.

## 6. Security and privacy findings

**Private build plan**
- `docs/inputs/BUILD_PLAN.md` is not tracked or staged (`git ls-files --cached docs/inputs` -> 0 entries).
- sha256 is still `a1956d798b98a0eee7b33a5c6137b269fd0d7860ce1ac7e0703b928f0953575b`.
- There are no commits, so there is no history to leak.

**Ignored local folders:** `git check-ignore -v` confirms `docs/inputs/`, `.private/`, `review-archives/` and
`.venv/` are all ignored.

**Staged content:** all 102 staged files were read with `git show :path` and scanned.
- 0 secret-pattern hits.
- 2 e-mail-like strings, both allow-listed test data in `tests/test_security.py`.
- `kb scan-secrets`: PASS (101 files). `kb privacy-check`: PASS (2 local denylist terms loaded; terms not shown).
- No private term appears in this report.

**Where each check runs**

| Check | Locally (`make validate`) | GitHub Actions |
|---|---|---|
| Secret patterns | yes | yes |
| E-mail addresses | yes | yes |
| Private folders untracked and ignored | yes | yes |
| Personal-term denylist (`.private/denylist.txt`) | yes | **no**: the file is never committed (D-024), so CI only warns `no-denylist` |
| Pre-commit enforcement | none installed | n/a |

**Safe public-release review procedure** (owner-run, before the first push or any visibility change):
1. `git status` and `git diff --cached --name-only`: confirm nothing under `docs/inputs/`, `.private/` or
   `review-archives/` is listed.
2. `sha256sum docs/inputs/BUILD_PLAN.md` matches the recorded hash (the original is intact and untouched).
3. Update `.private/denylist.txt` with every private term and its variants (names, handles, employer, exam), then run
   `make validate-safe` and `PYTHONPATH=tools .venv/bin/python -m kb privacy-check`. Both must PASS.
4. Scan everything that will be pushed, including any history: `git log -p | grep -i -f .private/denylist.txt`
   must return nothing. Run it locally and never paste its output anywhere.
5. Confirm the institution-wording corrections (s7) and the owner's MASTER_PROMPT decision are applied.
6. Replace the `OWNER` placeholders, pin the Actions to commit SHAs, and add CODEOWNERS.
7. Create the repository as **private** first. Let the CI run and pass, enable branch protection and private
   vulnerability reporting, and only then switch to public.
8. Record the release approval in DECISIONS.md and the manifest (`evidence.release.approved_by: project-owner`).

## 7. Public documentation: benchmark-institution references
- **Scale:** 94 matching lines in 9 files, identical in the staged and working-tree versions.
- **Where:** no learner-facing or public-facing file (README, NOTICE, content, public plan, manifest, catalogue) names
  the institution. NOTICE.md carries a clear no-affiliation statement.

| Class | Typical lines | Recommendation |
|---|---|---|
| Legitimate syllabus mapping | 29 `iitr-outcome` cells in phase0/02; 7 `iitr-mapped` cells in phase0/03; 36 lines in the historical `curriculum-proposal.yaml` | Replace the token with `benchmark` in phase0/02 and phase0/03 (matches the manifest). Keep the historical YAML; its header already maps old tokens to the manifest |
| Factual reference or attribution | MASTER_PROMPT l.101, 352; phase0/01 l.78; 02 l.7; 04 l.27, 55; 06 l.15; M0-05 l.46 | Keep **one** named attribution per document, with a no-affiliation note |
| Unnecessary repetition | e.g. phase0/00 l.15, 47; 01 l.79, 81; 06 l.10, 16; M0-05 l.34, 43, 95 | Replace with "benchmark" wording (exact replacement texts in Audit B s4) |
| Potentially misleading framing | phase0/03 l.25 'IITR modules covered "one-to-one"'; phase0/06 l.14 heading "Branding and IIT Roorkee" | 03:25 -> "Benchmark modules with a proposed counterpart (unverified)"; 06:14 -> "## Branding and the benchmark institution" |

- **No wording claims affiliation, accreditation or equivalence.** The two misleading-framing items are framing risks
  only.
- **MASTER_PROMPT.md** is the owner's contract, and both of its mentions are prohibitions. Agents leave it unchanged;
  the owner decides before publication whether to neutralise it, and records that decision.
- **Corrections were proposed, not applied**, because this audit's edits are limited to governance records.
- **Review archives:**
  - v1 (`review-archives/phase0-review-bundle.zip`, sha256 `7f45fdf1…`) is kept unchanged.
  - v2 (`phase0-review-bundle-v2.zip`, sha256 `5511f94f…`) contains the current Phase 0 documents plus
    `OBSOLETE-FINDINGS-v2.md`, which lists the earlier findings the implementation has made obsolete.
  - `PRIVATE-original-build-plan.zip` is unchanged.
  - All archives are git-ignored.

## 8. Repository hygiene

**Git status**
- Branch `master`, **no commits**.
- **Staged: 102 files, unchanged by this audit** (index tree `c5488b15…` before and after).
- Unstaged: 8 files carrying the D-027 governance edits made by this audit:
  - CLAUDE.md, README.md
  - docs/ARCHITECTURE.md, docs/CONTEXT_HANDOFF.md, docs/DECISIONS.md, docs/PROGRESS.md, docs/TASK_BOARD.md
  - docs/phase0/00-PHASE0-REPORT.md
- Untracked: `docs/phase1/` (this report and two audit reports).

**Staged by top-level directory:** docs 27, tests 15, tools 11, templates 11, schemas 8, .github 7, .claude 5,
content 2, and 1 each for the following files at the repository root: .gitignore, CLAUDE.md, CODE_OF_CONDUCT.md,
CONTRIBUTING.md, LICENSE, LICENSE-CONTENT, MASTER_PROMPT.md, Makefile, NOTICE.md, README.md, SECURITY.md,
curriculum, kb.yaml, pyproject.toml, requirements-dev.txt, resources.

**Other hygiene items**

| Item | Status |
|---|---|
| Ignored private files present | `docs/inputs/BUILD_PLAN.md`, `.private/denylist.txt`, `review-archives/*` (plus `.venv/`, caches) |
| Licences | `LICENSE`: MIT with the line "Copyright (c) 2026 Free AI/ML Knowledge Base contributors". `LICENSE-CONTENT`: byte-identical to the SPDX CC BY-SA 4.0 text |
| Placeholders | `kb.yaml` l.4 `OWNER/...` (this disables the Colab-badge target check); `.github/ISSUE_TEMPLATE/config.yml` l.1, 6, 9. `TBD-brief` in phase0/02 is intentional |
| CODEOWNERS / branch protection | **CODEOWNERS missing.** Branch protection is impossible without a remote (P1-23) |
| Actions pinning | `actions/checkout@v4`, `actions/setup-python@v5`, `actions/upload-artifact@v4`: **tag-pinned, not SHA-pinned** (P1-16) |
| Positive points | `permissions: contents: read`, `persist-credentials: false`, no secrets, timeouts set, Python dependencies pinned with `==` |

## 9. Outstanding limitations
1. **CI is untested on GitHub.** No remote, so GitHub Actions, Pages, fork PRs and branch protection were not observed.
2. **Resource URLs are unconfirmed.** No catalogue URL was fetched live; access conditions and account requirements
   are inferred.
3. **Colab was never exercised.** The fresh-Colab check is a manual owner step.
4. **There is no evidence about real lessons yet.** No real lesson exists, so all evidence of educational quality is
   still to come. A passing build is not evidence of educational quality.
5. **The lesson-writer skill has not been loaded in a fresh session.**
6. **The benchmark syllabus is not in the repository,** so the 29 benchmark mappings remain unverified claims.
7. **The denylist check is local-only and depends on owner discipline.**
8. **The catalogue is English-only**, and data.gov.in is India-specific.

## 10. Deferred items (not required for accepting Phase 1)

| Item | When | Owner |
|---|---|---|
| P1-16 SHA-pin Actions; replace `OWNER` placeholders | before going public | Orchestrator + owner |
| P1-18 browser-check the 9 unverified entries and all URLs; PY4E chapter URL | before each lesson cites them (pilot items in C2) | Resource Researcher |
| P1-19 confirm D-023 maintenance targets and the Code of Conduct wording | before going public | **Owner** |
| P1-20 apply the institution-wording corrections (s7); decide on MASTER_PROMPT | before going public | **Owner** |
| P1-21 load the lesson-writer skill in a fresh session | before Milestone 2 drafting | Orchestrator |
| P1-22 confirm the denylist covers every variant | before any push | **Owner** |
| P1-23 CODEOWNERS and branch protection | when the repository exists | Owner |
| Prerequisite refinements (s5) | before the affected modules' briefs | **Owner** decision |
| A-07/A-08 git-path tests and better error messages | Milestone 4 | Orchestrator |
| No-install, no-account execution path (F7, F-06) | Milestone 3 evaluation | Owner decision |

## 11. Recommended acceptance criteria and recommendation

**Accept Phase 1 when the owner confirms:**
1. **C1:** The owner has read this report and the two audit reports, and explicitly accepts Phase 0 and Phase 1
   (recorded in DECISIONS.md).
2. **C2 (resolves the High finding):** the catalogue's status vocabulary distinguishes `licence-source-verified` from
   URL-and-licence verification (add `url_checked`). The two pilot resources' live URLs, including the PY4E chapter
   URL, are confirmed in a browser before the pilot brief is approved.
3. **C3:** the owner decides the pilot's access policy, either "Colab with a Google account or a local install, and
   read-only otherwise" accepted for the pilot, or a requirement for a no-install, no-account path, recorded in the
   brief.
4. **C4 (small engine hardening; about 1 hour):**
   - match private folders at any depth (A-04);
   - include `.svg` in the scans (A-05);
   - add a regression test for a crashing starter (A-06);
   - optionally add a pre-commit privacy hook (A-03).
5. **Then, separately:**
   - **C5:** the owner approves (or amends) the pilot brief;
   - **C6:** the owner explicitly authorises Milestone 2.

**Not required for Phase 1 acceptance, but required before going public:** items P1-16, P1-19, P1-20, P1-22 and
P1-23, and the release procedure in s6.

### Recommendation: **ACCEPT WITH CONDITIONS**
**Why:**
- The engine does what Phase 1 asked, and independent re-runs confirm it: 117 tests, a clean validation run, correct
  curriculum counts, and all five previously missed defects now caught.
- Privacy boundaries hold.
- The one High finding is a labelling and honesty issue in the resource catalogue, not an engine defect. It must be
  fixed before any lesson cites a resource as verified.
- The Medium items are either pre-publication hardening or owner decisions on teaching design.

**Nothing in Milestone 2 should start until C1-C6 are met.**
