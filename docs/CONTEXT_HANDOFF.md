# Context handoff (restart instructions)

**Current state (2026-11-30, latest):** local release candidate. 58/58 lessons `qa_passed`, 8/8 projects `reviewed`
(evidence in the manifest), site/PDF/offline build, CI workflows written (never run on GitHub). Final audit:
docs/agent-reports/WO-Z1-final-audit.md. Final report: docs/V3-FINAL-REPORT.md. Nothing pushed or published.
Remaining human gates: owner review of each lesson, beta learners, repository creation, push, Pages, publication.
**Everything below this paragraph is history, oldest first; the latest checkpoints are at the end of the file.**

---

**State (2026-11-19, corrected by D-027):** Phase 0 completed, **awaiting explicit owner acceptance**. Phase 1 (content-production engine) implementation completed, **awaiting owner acceptance**; acceptance audit in docs/phase1/. Milestone 2 is **not authorised**.
The pilot brief M01-L01 is at `brief_draft`, **waiting for the Project Owner's approval**. No lesson text or lesson
notebook exists. Nothing is committed or pushed. The Phase 1 snapshot is staged (102 files); audit edits made afterwards are unstaged.

**Read first:** `CLAUDE.md`, `docs/TASK_BOARD.md` (Milestone 2 tasks and open follow-ups), tail of `docs/PROGRESS.md`,
`docs/agent-reports/P1-17-independent-review.md`.

**Private, never stage:** `docs/inputs/BUILD_PLAN.md` (sha256 `a1956d798b98a0eee7b33a5c6137b269fd0d7860ce1ac7e0703b928f0953575b`),
`.private/denylist.txt`, `review-archives/`. All are git-ignored. `kb privacy-check` must pass before any commit.

**Environment:** `make setup` recreates `.venv` (PyPI reachable). Most websites, GitHub API and Colab are not reachable
from this container; raw.githubusercontent.com is.

**Next actions:**
0. Wait for the owner's explicit acceptance of Phase 0 and Phase 1 and authorisation of Milestone 2. Do nothing in Milestone 2 before that.
1. Project Owner reviews and approves the pilot brief (P2-01): set `brief_status: approved` and `approval` in the
   brief, add `evidence.brief` and `status: brief_approved` for M01-L01 in `curriculum/manifest.yaml`, run `make validate`.
2. Then use `.claude/skills/lesson-writer` for P2-02 and follow the Milestone 2 sequence on the task board.

**2026-11-20:** P1-25 remediation done (C4 complete; C2 tooling complete, browser checks open). Prerequisite proposal P1-26 awaits the owner. All P1-25 edits are unstaged.

**2026-11-20 (later):** Phase 0/1 accepted (D-032). Waiting on the owner for: C2 browser checks, C3 runner decisions, prerequisite mapping approval -- see docs/phase1/DECISION-REPORT-2026-11-20.md. Pilot brief stays draft; Milestone 2 not authorised.

**2026-11-20 (end of delegated run):** pilot M01-L01 at `qa_passed` (hash b4221609); report docs/phase2/M2-PILOT-REPORT.md. Next: owner human review + fresh-Colab run, then one beta learner. Prerequisite mapping applied (75 links). Runner prototype hardened. Network allow-list now includes 4 learning-resource hosts.

**Pending owner items:** pilot brief approval; D-023 targets and Code of Conduct wording (P1-19); Phase 0 benchmark
references before going public (P1-20); repository creation and the first commit (owner-gated).

## V3 autonomous build -- live state (update at each checkpoint)
**Contract:** MASTER_PROMPT_V3_AUTONOMOUS.md (D-047). Agent rules: docs/agents/COMMON-RULES.md; authoring: docs/agents/AUTHOR-WORK-ORDER.md.
**Orchestrator scripts:** scripts/orchestrator/manifest_sync.py (briefs | approve-briefs | set), merge_resources.py.
**Checkpoint 2026-11-20 ~16:30 UTC:**
- Commits: 8caa39b, ece22c2 on local `main`. Backup: /home/user/backups (verified).
- Briefs: all 57 written (WO-A1..A4; A3 = M04/M05/M05B finishing). M00 + M01 briefs approved (delegated).
- Resources: WO-A1 verified + merged (catalogue 43). Verifying: WO-A2 (M02/M03), WO-A4 (M06/M07/CX); WO-A3 pending its brief agent.
- Authoring running: WO-B00 (M00), WO-B01a (M01-L02..04), WO-B01b (M01-L05..08).
- Website WO-W1 running; DevOps WO-D1 done (hooks, workflows, Pages gated).
**Next steps:** merge verified resources -> `manifest_sync.py briefs` -> validate -> `approve-briefs` -> author per module ->
educational review + QA per module -> revision -> confirmation -> record evidence (`manifest_sync.py set`) -> commit.
Then projects (WO-P1), integration (WO-F1), final audit (WO-Z1).
**Checkpoint 2026-11-20 20:30 UTC (after usage-limit pause):** commit 67f4034. 57 briefs written; 54 approved
(all except M04/M05/M05B = 17 waiting for WO-R1c resource verification, and M07-L01/L02 waiting for dataset licences).
Catalogue 95 entries. Resumed agents (batch 1 of 2, max ~4 concurrent to respect usage limits): WO-W1 website,
WO-R1c resources, WO-B00 (M00), WO-B01a (M01-L02..04). Queued to resume (SendMessage to the same agent ids):
WO-B01b (M01-L05..08, a348fa0456f0685b8), WO-B06a (M06-L01..04, a5ece1b86632fe8f4), WO-B06b (M06-L05..07,
abe1ee09246e26fb3), WO-B07cx (CX + M07-L03/04, a7ad287b70700fcef). Not yet started: M02/M03/M04/M05/M05B/M07-L01/L02
authoring; all reviews; projects; integration; final audit.
**Checkpoint 20:45 UTC:** website WO-W1 done (81 pages, browser check 38/38). Resources 124 (WO-R1a-d merged; D-057).
55 briefs approved; M04-L02/M05-L01 being re-specified off load_diabetes (WO-A3fix). Authoring queue (max ~4 agents):
running B00, B01a, B01b; resume B06a/B06b/B07cx by SendMessage; then new: B02a (M02-L01..03), B02b (M02-L04..06),
B03a (M03-L01..04), B03b (M03-L05..07), B04a (M04-L01..04), B04b (M04-L05..07), B05 (M05), B05B (M05B), B07a (M07-L01..02).
After each author finishes: kb checks -> manifest_sync set drafted (authoring.drafted_by ai:lesson-writer) -> checks_passed
-> module review (edu + QA) -> revision -> confirmation -> evidence -> commit.
**Checkpoint 2026-11-21 01:25 UTC (second usage-limit pause):** commit e207e35. Concurrency now max 3 agents.
Drafted + gated (checks_passed): M00-L01..05, M01-L02..08 (M01-L01 qa_passed; needs "runner not available yet" fix).
M06: L01-L03, L05 have lesson files (unreviewed, ungated); L04 partial; L06-L07 not started.
Resumed: RV-M00 edu (a666fc49aa4bd3268), RV-M00 QA (a004a680fcc2d8298), RV-M01 edu (a67a9c43fab9f8e47).
Queued resumes: RV-M01 QA (ac77b749b30c20fe1), WO-B06a (a5ece1b86632fe8f4), WO-B06b (abe1ee09246e26fb3),
WO-B07cx (a7ad287b70700fcef). Not started: authors for M02, M03, M04, M05, M05B, M07-L01/L02; projects; final audit.
**Checkpoint 2026-11-21 ~03:00 UTC:** M00 + M01 complete (13 lessons qa_passed + pilot). M06 drafted+gated, reviews
running (RV-M06 edu a82dac1e357ec0991, QA a1cc813a3b80f8226). Authors running: M02-L01..03 (a0189833b905e69f0),
M02-L04..06 (adf81f235b2fde7f2). Queued: resume WO-B07cx (a7ad287b70700fcef: CX + M07-L03/04); new authors M03a/M03b,
M04a/M04b, M05, M05B, M07-L01/L02; then projects, integration, final audit.
**Checkpoint (third usage-limit pause, resets 06:20 UTC 2026-11-21):** resume by SendMessage, max 3 at once:
RV-M06 edu a82dac1e357ec0991, RV-M06 QA a1cc813a3b80f8226, WO-B02a a0189833b905e69f0, WO-B02b adf81f235b2fde7f2,
then WO-B07cx a7ad287b70700fcef; then new authors M03a/b, M04a/b, M05, M05B, M07-L01/02.
**Checkpoint (fourth usage-limit pause; resets 11:20 UTC 2026-11-21):** done qa_passed: M00, M01, M06 (21 lessons incl. pilot).
M02 drafted+gated, QA pass; resume RV-M02 edu (a3167c1dd8c3546cf). Resume authors: WO-B03a (a1e607d52906f9b96),
WO-B03b (a713b37ac674aa821), WO-B07cx (a7ad287b70700fcef). Then new: M04a/b, M05, M05B, M07-L01/02; reviews; projects;
integration; final audit. Max 3 concurrent agents.
**Checkpoint 2026-11-30 (resume run, Sonnet authoring per D-060):** qa_passed: M00, M01, M02, M06 (26). Drafted+gated:
M03 (7, reviews running: edu a35c264de4e2277a2, QA a063aa558dd735617), M04-L01..04, CX-L01..04, M07-L03/04.
Authoring running: M04-L05..07 (a1126040dea7061d8), M05 (a51540d66c64488b9). Next: M05B author, M07-L01/02 author,
M04 reviews, CX+M07 reviews, M05+M05B reviews, revisions/confirmations, projects, integration, final audit.
**Checkpoint (usage-limit pause, resets 12:10 UTC):** resume by SendMessage (max 3): RV-M03 edu (a35c264de4e2277a2),
WO-B04b M04-L05..07 (a1126040dea7061d8), WO-B05 M05 (a51540d66c64488b9), then WO-B05B M05B (af2baec7fbacd58f5).
Then: M07-L01/02 author (new, Sonnet), M04 reviews, CX+M07 reviews, M05+M05B reviews, revisions/confirmations,
projects, integration, final audit. Workflow: docs/agents/V3-RESUME-WORKFLOW.md.
**Checkpoint 2026-11-30 ~14:30 UTC:** commit b1ed6ce. qa_passed 40 (M00-M04, M06 + pilot). All 58 lessons drafted.
Remaining lessons: M05 (6; L03 too slow, L04 mistake-count), M05B (4), CX (4), M07 (4).
Running: RV-M05 edu (a312c0b1185f1f227, covers M05+M05B), RV-M05 QA (a400f2d1ff22efec8), RV-CXM07 edu (aefe95ffca45f9633).
Next: RV-CXM07 QA; revisions + confirmations; then projects (WO-P1), integration (WO-F1 incl. D-064 page weight,
D-059 optional-cell runner), final audit (WO-Z1).
**Pause (resets 17:10 UTC 2026-11-30):** resume RV-M05 edu a312c0b1185f1f227, RV-M05 QA a400f2d1ff22efec8, RV-CXM07 edu aefe95ffca45f9633.

## Checkpoint 2026-11-30 22:30 UTC
- All 58 lessons qa_passed (commit 656e23d). sitegen project gating + notebook links D-068 (01ca13e).
- Running: WO-P1b portfolio projects PRJ-M04..M07 (Sonnet, agent ac488b28f65a9c59a, resumed after 5-h limit);
  RV-P1a revision of guided PRJ-M01..M03 (Sonnet, agent a9525919aeac563d6). Review: docs/agent-reports/RV-P1a-review.md.
- Next: confirm RV-P1a; review P1b (Opus) > revise > confirm; set project status qa_passed in manifest with evidence;
  integration (D-064 search weight, D-059 kb:optional runner); final audit; local RC tag; backup.

## Checkpoint 2026-11-30 (late)
- All 58 lessons qa_passed; all 8 projects `reviewed` with evidence (767093b). Integration done (D-064, D-068, D-070, D-071).
- Running: WO-Z1 final independent audit (Opus, agent a831b04982506ab98) -> docs/agent-reports/WO-Z1-final-audit.md.
- Next: fix audit findings; final make test/validate; local tag v1.0.0-rc1 (no push); new verified backup; final report.
