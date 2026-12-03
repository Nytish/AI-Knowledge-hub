# Progress

## 2026-11-19 -- Milestone 0 (Discovery and architecture)
- Source documents preserved: `docs/inputs/BUILD_PLAN.md` (sha256 `a1956d79...3575b`, byte-identical to the upload, 138 lines) and `MASTER_PROMPT.md` V2.1 (sha256 `0cb3ff1e...202e4`).
- Deliverables A-M produced in `docs/` and `docs/phase0/`; see `docs/phase0/00-PHASE0-REPORT.md`.
- Checks actually run: script validation of the proposed curriculum (58 lessons across 10 modules, per-module counts match the plan, 61 outcomes, every lesson mapped, 8 module projects); `cmp` of the source plan; tool-version and network probes. Details in the report.
- Not done (by design): lessons, notebooks, website, pilot, git commits to a remote, repo creation.
- Awaiting: owner approval of Phase 0 and answers to Q1-Q10.
- M0-05 independent review done (`docs/agent-reports/M0-05-consistency-review.md`): no High findings; 11 Med/Low findings fixed in the same session. The reviewer re-ran the plan hash, YAML counts and tool versions; it did not re-run network probes.
- 2026-11-19: owner answers to Q1-Q10 and the public-identity rule recorded (DECISIONS D-004..D-013). Owner first name replaced by the role "Project Owner" in `CLAUDE.md` and `MASTER_PROMPT.md` (so `MASTER_PROMPT.md` now differs from the original upload, sha256 `0cb3ff1e...202e4`). Personal-detail scan: private details found only in the original plan and generic wording in Phase 0 reports (sanitised later the same day).

## 2026-11-19 -- Phase 0 corrections and approval (delegated)
- Privacy: owner name replaced by role; generic employer/exam/employment wording removed from Phase 0 docs and one agent report; private plan removed from the git index (`git rm --cached`, file kept) and git-ignored (`docs/inputs/`); sha256 still `a1956d79...3575b`.
- Phase 0 docs updated to the owner's decisions (Q1 split into guided/portfolio projects; Q1-Q10 decided).
- Phase 0 approved under the owner's delegated authority (D-014).

## 2026-11-19 -- Milestone 1: content-production engine
- Built: schemas (7), canonical manifest (58 lessons / 61 outcomes / 8 projects: 3 guided + 5 portfolio / 66 prerequisite edges), templates (11), `tools/kb` validators + CLI, 106 pytest tests, toy fixture lesson, CI workflows (PR changed-file + weekly full), lesson-writer skill + 4 agent definitions, licences (SPDX texts), NOTICE, README, contributor/security/maintenance docs, authoring guide, sanitised public plan, resource catalogue (21 entries; 12 verified from source-repository licence files, 9 unverified), pilot brief M01-L01 (`brief_draft`).
- Agents: P1-08 resource researcher and P1-13 docs writer ran in parallel on disjoint files; P1-17 independent reviewer ran after integration (read-only).
- Checks run (actual results): `make test` -> 106 passed; `make validate` -> OVERALL PASS; `kb run-lessons --all` -> PASS (no lesson notebooks yet); notebook-execution and exercise tests ran against the fixture and the template in a real Jupyter kernel.
- Not done by design: lessons, notebooks, website, commits, pushes, publication.
- P1-17 independent review (read-only subagent): 0 High, 7 Medium, 13 Low; 23 injected defects, 18 caught, 2 missed (force-tracked `review-archives/`, `.private/`), 2 crashed (empty manifest, broken front matter), 1 confirmed a pilot-brief design conflict. All fixed the same day (P1-24): wider private paths; no lesson files before drafting; owner identity `project-owner` required for brief/owner-review/release evidence; hash covers every lesson file except the brief; objectives must match the brief; every quiz objective assessed (error); `KB_NO_EXEC` / `make validate-safe`; clean errors for malformed YAML; `--strict` transitions in PR CI; push base uses `github.event.before`; Makefile targets; ARCHITECTURE aligned with code; pilot brief: challenge starter uses a comment not a crashing line, honest account wording, no-account/no-install gap recorded, name-tag quiz question, bool assessed, `//` wording. Process note F19 (task marked done before its evidence existed) acknowledged. Re-run: 117 tests passed.

## 2026-11-19 -- Governance correction (D-027) and Phase 1 acceptance audit
- Owner asked that technical checks not be treated as owner acceptance. Records corrected by appending D-027 (D-014 kept as history): Phase 0 completed, awaiting explicit owner acceptance; Phase 1 implementation completed, awaiting owner acceptance; pilot brief awaiting approval; Milestone 2 not authorised.
- Phase 1 acceptance audit started; report at docs/phase1/PHASE1-ACCEPTANCE-REPORT.md. Audit edits are left unstaged (the staged Phase 1 snapshot, index tree c5488b15, is not modified).

## 2026-11-20 -- P1-25 remediation of acceptance-audit findings (no Milestone 2 work)
- Parallel workers on disjoint files: WS1 engine (A-02..A-08: nested private paths, .svg/.xml scanning, crashing-starter tests, git-path tests, parser line/column in errors, clear missing-key errors, OWNER placeholder warning, opt-in pre-commit hook); WS2 resources (C2 vocabulary, schema, rules, 21-entry migration: 12 licence-source-verified, 9 unverified, none URL-checked); WS3 docs (institution wording per Audit B s4 -- remaining mentions are the audit's "keep" rows; vocabulary in QUALITY_GATES/CONTRIBUTING/agent/skill; PROJECT_VISION project count). Coordinator: wired `fully_verified` into brief approval and publication checks, ARCHITECTURE s5, prerequisite proposal (D-029, not applied), records.
- Results: `pytest` 143 passed; `kb validate-all` PASS with 3 expected warnings (pilot brief resources are licence-source-verified only; kb.yaml OWNER placeholder); `sh scripts/pre-commit` exit 0. Staged snapshot unchanged (index tree c5488b15); all changes unstaged.
- Independent review P1-25-REVIEW: see docs/agent-reports/P1-25-REVIEW.md.
- P1-25-REVIEW (independent, read-only): PASS -- 0 Critical/High/Medium, 2 Low, 1 Info, 2 Nit; every claimed fix re-injected and confirmed. Fixed afterwards by the coordinator: R-01 impossible dates now reported (`invalid-date`) instead of a traceback; R-02 lesson.md may cite only url-and-licence-verified resources; R-05 each check date ages separately (one existing test updated to the corrected rule) and import order. R-03/R-04 informational, no change. Final: `pytest` 146 passed; `kb validate-all` PASS (0 errors; 3 expected warnings); `sh scripts/pre-commit` exit 0; index tree c5488b15 unchanged; manifest and MASTER_PROMPT unchanged; private plan hash unchanged.

## 2026-11-20 -- Owner decisions C1-C6 (D-032..D-037)
- Phase 0 and Phase 1 accepted by the owner (engine/architecture/docs only; no publication, remote Git or lesson production). C4 accepted. C2 pending owner browser checks. C3 access policy adopted; Pyodide runner prototype under investigation. Prerequisite mapping table prepared for approval. Pilot brief remains `brief_draft`; Milestone 2 not authorised.
- C2 sheet prepared (docs/phase1/verification/C2-pilot-resources.md; browser fields empty pending the owner). C3 policy recorded (D-034) and incorporated in the pilot brief (still `draft`); Pyodide 314.0.7 browser-runner prototype built by a worker (prototypes/browser-runner/, vendor git-ignored) and its headless test re-run by the coordinator: ALL PASSED; first use 13.5 MB uncompressed. Prerequisite mapping revision 2 (projects require all lessons of their module; dry run PASS, 75 links). Decision report: docs/phase1/DECISION-REPORT-2026-11-20.md. Checks: pytest 146 passed; validate-all PASS (3 expected warnings); index tree c5488b15 unchanged; manifest unchanged; private plan hash unchanged.

## 2026-11-20 -- Delegated completion (D-038) and Milestone 2 pilot
- C2: network allow-list extended with owner approval (4 learning-resource hosts); independent headless-Chromium check (no sign-in, screenshots): both pilot resources PASS -> `url-and-licence-verified`; py4e chapter URL confirmed; licence discrepancy recorded (D-042).
- C3: runner hardened (lazy load: page open 4.9 KB; first Run 6.35 MB gzip; throttled first output 35 s, later runs ~56 ms; MPL-2.0 text; checksummed vendor) -> D-039.
- Prerequisite mapping applied (D-040): 75 links; projects require all lessons of their module; portfolio projects also require M03-L07.
- Pilot brief approved (delegated, D-043). Lesson M01-L01 drafted by ai:lesson-writer; automated checks re-run by the orchestrator (validate-lessons, notebook execution, exercise proof, validate-all: PASS; pytest 146 passed) -> `checks_passed`. Independent educational review and technical QA in progress.
- Pilot M01-L01: review 1 changes_requested (3 Major) -> revision 1 (+ brief amendment D-044, D-045) -> review 2 pass (0 Major) / QA 2 pass -> minor fixes -> confirmation pass on final hash b4221609 -> **`qa_passed`** (D-046). Report: docs/phase2/M2-PILOT-REPORT.md. pytest 147 passed; validate-all PASS (1 expected warning: OWNER placeholder). Waiting for the owner's human review and a beta learner.

## 2026-11-30 -- V3: all lessons qa_passed; projects; integration
- M05 + M05B revised and independently confirmed -> all 58 lessons `qa_passed` (656e23d). Thread limits in the kb executor (D-067).
- Guided projects PRJ-M01..M03: authored, reviewed (RV-P1a), revised, confirmed -> manifest `reviewed` with evidence (bd45c0a); PRJ-M02 retitled (D-069).
- Portfolio projects PRJ-M04..M07 (incl. capstone) authored (WO-P1b); review in progress.
- Integration: project pages gated on review + notebook links (D-068); search index slimmed and PNGs compressed, all pages < 500 KB gzip (D-064); axe WCAG 2 A/AA 0 violations on 9 pages light + 8 dark after contrast/scroll-region fixes (D-070); browser check ALL PASSED; module PDFs and offline ZIP build; CI executes project notebooks; reference solutions strict (D-071).
- Checks: make test 223 passed; kb validate-all PASS (0 errors).

## 2026-12-01 -- Final audit fixes and local release candidate
- All 8 projects `reviewed` (RV-P1b-1, RV-P1b-2 review > revision > confirmation). Final independent audit WO-Z1: GO for local RC; dispositions D-072.
- F-04: CC BY 4.0 data credit added to 11 lessons (AT-1, confirmed); lessons re-gated and re-recorded `qa_passed` with the original review evidence plus the AT-1 confirmation.
- Git history scanned against the private denylist (counts only): 0 matches in files and commit messages.
- Final checks: make test 224 passed / 1 skipped; make validate PASS (2 known warnings); run-lessons --all PASS (328 s); 16 project notebooks PASS; site build with runtime + browser check ALL PASSED. Report: docs/V3-FINAL-REPORT.md. Local tag v1.0.0-rc1; backup in /home/user/backups.

## 2026-12-02 -- Pre-push readiness check (fresh clone of v1.0.0-rc1)
- Fresh clone: private plan absent; runtime fetched and checksum-verified by fetch_vendor.sh; site (with runtime), 10 PDFs and offline ZIP build; 0 broken internal links except the 404 page (root-relative links until `site_url` is set with the real repository); 58 lesson pages + notebook downloads, 18 with the in-browser runner; 8 project pages with starter, reference solution and rubric; browser check ALL PASSED.
- Visual review found stale or repeated text: home "Where we are" note and learning-path "coming soon" text (fixed: shown only when lessons are missing), and "You will be able to: You will be able to ..." in lesson summaries (fixed: prefix dropped under the heading). One unexplained `make test` failure, not reproduced in 3 later full runs (225 passed).
- Tagged v1.0.0-rc2 (local only).
