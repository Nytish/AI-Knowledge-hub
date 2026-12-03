# Task board

Status values: `todo | in_progress | blocked | review | done`. Update after each task with evidence.

## Milestone 0 -- done
M0-01..M0-05 done (see docs/PROGRESS.md). M0-06 Phase 0 acceptance: **accepted by the owner 2026-11-20 (D-032)**; history: D-014 (delegated), D-027 (correction).

## Milestone 1 -- Content production foundation
**Status: ACCEPTED by the owner 2026-11-20 (D-032); earlier status D-027 kept as history. Acceptance audit: docs/phase1/PHASE1-ACCEPTANCE-REPORT.md.**

| ID | Task | Owner agent | Status | Evidence |
|---|---|---|---|---|
| P1-01 | Record owner decisions and Milestone 1 decisions | Orchestrator | done | docs/DECISIONS.md D-003..D-026 |
| P1-02 | Repo scaffold, licences, NOTICE, `.gitignore`, private plan untracked, sanitised public plan | Orchestrator | done | LICENSE, LICENSE-CONTENT (SPDX text), NOTICE.md, docs/public/BUILD_PLAN.public.md; `kb privacy-check` PASS |
| P1-03 | JSON Schemas (manifest, brief, lesson, quiz, exercises, resources, rubric) | Orchestrator (Curriculum role) | done | schemas/; exercised by tests |
| P1-04 | Canonical manifest seeded from approved proposal, prerequisites, project tiers | Orchestrator (Curriculum role) | done | curriculum/manifest.yaml; `kb validate-curriculum` PASS (58/61/8, 66 edges) |
| P1-05 | `validate_curriculum` + tests | Orchestrator (QA role) | done | tests/test_curriculum.py |
| P1-06 | Templates (brief, lesson, notebook, quiz, exercises, project brief + rubric, reviews, release, beta form) | Orchestrator | done | templates/; `kb validate-templates` PASS |
| P1-07 | Exercise/quiz conventions with tested reference solutions | Orchestrator (Notebook role) | done | `kb test-exercises`; tests/test_notebooks.py |
| P1-08 | Resource catalogue + licence verification | Resource Researcher subagent | done | resources/catalogue.yaml (21 entries: 12 verified, 9 unverified); docs/agent-reports/P1-08-resource-verification.md |
| P1-09 | Lesson, notebook, secret validators | Orchestrator (QA role) | done | tests/test_lessons.py, test_notebooks.py, test_security.py |
| P1-10 | Status workflow enforcement, content hash, status report | Orchestrator (DevOps role) | done | tests/test_status.py |
| P1-11 | lesson-writer skill + specialist agent definitions | Orchestrator | done (load test pending) | .claude/skills/lesson-writer/SKILL.md, .claude/agents/*.md |
| P1-12 | CI workflows (PR changed-file; weekly full) | Orchestrator (DevOps role) | done (not run on GitHub) | .github/workflows/; same commands pass locally |
| P1-13 | Contributor, security, maintenance docs, issue/PR templates | Docs subagent | done | CONTRIBUTING.md etc.; docs/agent-reports/P1-13-contributor-docs.md |
| P1-14 | Pilot brief M01-L01 | Orchestrator (Lesson Author role) | done -- **awaiting owner approval** | content/m01-python-fundamentals/m01-l01-variables-and-data-types/brief.md |
| P1-15 | Milestone 1 report | Orchestrator | done | docs/PROGRESS.md, final report |
| P1-17 | Independent review of the engine and pilot brief | Reviewer subagent | done | docs/agent-reports/P1-17-independent-review.md (0 High, 7 Med, 13 Low) |
| P1-24 | Fix P1-17 findings | Orchestrator | done | F1-F18 fixed (F19 process note acknowledged; F20 -> P1-22); 11 regression tests added; 117 tests pass |

| P1-25 | Remediate acceptance-audit findings (C4 engine hardening, C2 vocabulary, wording, docs) | Parallel workers + coordinator | done; independent review PASS; awaiting owner acceptance | docs/agent-reports/P1-25-*.md; 146 tests |
| P1-26 | Prerequisite refinements | **Project Owner** | supported in principle (D-036); revision-2 mapping awaiting approval (not applied) | docs/phase1/proposals/P1-26-prerequisite-refinements.md |
| P1-27 | C3 browser-runner prototype (Pyodide) | Platform worker | done -- conditional GO, owner decisions pending | prototypes/browser-runner/, docs/phase1/C3-browser-runner-investigation.md |
| P1-28 | Decision report C2/C3/prerequisites | Orchestrator | presented; awaiting owner | docs/phase1/DECISION-REPORT-2026-11-20.md |

## Acceptance conditions (docs/phase1/PHASE1-ACCEPTANCE-REPORT.md s11)
| Condition | Status |
|---|---|
| C1 owner accepts Phase 0 and Phase 1 | **accepted by owner 2026-11-20 (D-032)** |
| C2 status vocabulary + browser check of the pilot's 2 resource URLs | tooling done (D-028); **owner browser checks pending (D-033)**; sheet: docs/phase1/verification/C2-pilot-resources.md |
| C3 pilot access policy (account / install) | **decided (D-034)**: 3-level policy; Pyodide prototype under investigation |
| C4 engine hardening | done; **accepted by owner (D-035)** |
| C5 pilot brief approval | **open -- owner** |
| C6 authorise Milestone 2 | **open -- owner** |

## Open follow-ups (not blocking the pilot)
| ID | Task | Owner | Status |
|---|---|---|---|
| P1-16 | Pin GitHub Actions to commit SHAs; replace `OWNER/REPO` in kb.yaml and issue config when the repo exists | Orchestrator, with owner | repository set (D-073); SHA pinning still todo (before going public) |
| P1-18 | Confirm the Python for Everybody chapter-2 URL (catalogue url is the site root); verify 9 unverified catalogue entries (Think Python, NPTEL, StatQuest, Colab, data.gov.in, UCI, sklearn toy data, Google Python class, freeCodeCamp) in a browser or with network access | Resource Researcher | todo |
| P1-19 | Confirm D-023 maintenance targets and the Code of Conduct wording | **Project Owner** | todo |
| P1-20 | Owner review of Phase 0 docs' benchmark references before the repo goes public (D-017) | **Project Owner** | todo |
| P1-22 | Confirm the local privacy denylist covers every private term and its variants (names, handles, employer, exam) | **Project Owner** | todo |
| P1-23 | Add `.github/CODEOWNERS` (Project Owner owns `curriculum/manifest.yaml`, `content/**/brief.md`, `resources/`) and branch protection when the repo exists | Project Owner | todo |
| P1-21 | Test that `.claude/skills/lesson-writer` loads in a fresh Claude Code session opened on the repo | Orchestrator | todo |

## Milestone 2 -- Pilot content workflow (**started 2026-11-20 under the owner's delegation D-038/D-043; pilot lesson only**)
| ID | Task | Depends on | Owner |
|---|---|---|---|
| P2-01 | Pilot brief approved (delegated, D-043); `evidence.brief` recorded | P1-14 | done |
| P2-02 | Draft lesson.md, notebook, quiz, exercises with the lesson-writer skill | P2-01 | done (ai:lesson-writer; docs/agent-reports/M01-L01-draft.md) |
| P2-03 | Automated checks -> `checks_passed` | P2-02 | done (orchestrator run; hash 5efd5f37) |
| P2-04 | Independent educational review | P2-03 | done: round 1 changes_requested, round 2 pass, confirmation pass |
| P2-05 | Technical QA -> `qa_passed` | P2-04 | done: pass (rounds 1-2 + confirmation); status qa_passed |
| P2-06 | Owner review incl. one fresh-Colab run; record hash -> `owner_review_passed` | P2-05 | **Project Owner -- NEXT** (steps in docs/phase2/M2-PILOT-REPORT.md) |
| P2-07 | One beta learner completes it (no-PII form) -> `beta_completed`; record timings | P2-06 | Project Owner |
| P2-08 | Re-estimate schedule from pilot timings | P2-07 | Orchestrator |
Publication of the pilot needs the website/release milestones (3-4) and owner release approval.

## V3 autonomous build (MASTER_PROMPT_V3_AUTONOMOUS.md; D-047..D-054)
| ID | Work order | Agent role | Depends on | Status |
|---|---|---|---|---|
| V3-00 | Backup + verification; local commits; hooks; deps; network | Orchestrator | -- | done (D-048, D-049) |
| WO-A1..A4 | Briefs for 57 lessons + resource proposals | Curriculum Researchers (4, parallel) | -- | done (58 briefs approved, delegated D-054) |
| WO-W1 | Website generator (MkDocs Material), runner integration, search, PDF, offline | Website + UX/a11y | -- | done |
| WO-D1 | CI/CD, Pages workflow (gated), Dependabot, security scans, Claude hooks | DevOps + Security | -- | done (CI never run on GitHub: no remote) |
| WO-R1 | Verify proposed resources (headless browser) | Resource Researcher | WO-A* | done (D-057) |
| WO-B* | Author lessons per module | Educational Content + Notebook Engineers | briefs approved, resources verified | done (58/58) |
| WO-E* / WO-Q* | Educational review / technical QA per module; revisions; confirmation | Reviewers, QA | WO-B* | done (58/58 qa_passed, 2026-11-30) |
| WO-P1 | 8 projects (3 guided, 5 portfolio incl. capstone): briefs, rubrics, starter + reference notebooks | Content + Notebook | modules authored | done (8/8 reviewed with evidence, 2026-11-30) |
| WO-F1 | Integration: full site, PDFs, offline, a11y/perf/security tests | Website, UX, Security | all content | done locally (D-064, D-068, D-070, D-071); D-059 deferred |
| WO-Z1 | Final independent QA audit + release candidate | QA Auditor | all | done: GO for local RC (docs/agent-reports/WO-Z1-final-audit.md); findings fixed or listed in docs/V3-FINAL-REPORT.md |
