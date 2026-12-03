# Milestone 2 pilot report -- M01-L01 Variables and data types (2026-11-20)

**Status: `qa_passed`. Waiting for the Project Owner's human review and one beta learner.** Lesson hash
`b422160925ecc716a323e8c0cb1828514cc8fbf750d0a6cb7bc13991a5384421`. Started under the owner's delegation (D-038).

## Pipeline as run (every step by a different agent from the one it checks)
| Step | Who | Result | Evidence |
|---|---|---|---|
| C2 resource check | independent agent, headless Chromium, no sign-in | both pages PASS (py4e chapter URL confirmed; licence discrepancy -> stricter licence, link-only) | docs/phase1/verification/C2-browser-check.md |
| C3 runner | platform agent | conditions met (lazy load, MPL text, checksums, throttled measurements) | docs/phase1/C3-browser-runner-investigation.md |
| Brief approval | orchestrator, delegated (D-043) | approved; amended after review 1 (D-044, D-045) | brief.md |
| Draft | ai:lesson-writer | 5 files, all checks pass | M01-L01-draft.md |
| Automated checks | orchestrator | PASS | manifest evidence |
| Educational review 1 | ai:educational-reviewer | **changes_requested** (3 Major, 8 Minor) | M01-L01-educational-review.md |
| Technical QA 1 | ai:technical-qa | pass | M01-L01-technical-qa.md |
| Revision 1 | ai:lesson-writer | 16/16 items addressed; exercise practice-2 added; challenge redesigned | M01-L01-revision-1.md |
| Educational review 2 / QA 2 | independent agents | pass (0 Major, 4 Minor) / pass | -review-2.md, -technical-qa-2.md |
| Minor fixes + confirmation | orchestrator / independent agent | pass on final hash | M01-L01-confirmation-3.md |

## What the pilot proved about the engine
- The review gate works: the first draft passed **every** automated check yet had three real teaching defects (a
  wrong `//` definition, a challenge whose answer was printed in the lesson, an objective with no exercise). Only the
  independent human-style review found them. Automated checks are necessary, not sufficient.
- Exercise proof works across runtimes: all 4 checks fail on starters and pass on solutions in Python 3.12, 3.13
  and the in-browser Pyodide 3.14.
- Known limit: a check cell cannot stop a learner typing the literal answer; the lesson discourages it explicitly.

## Timings (agent wall-clock, for re-estimation; owner time not yet measured)
Draft about 6.5 min; review 1 about 5.5 min (edu) and 8.5 min (QA); revision about 7.3 min; round 2 about 3 min (edu)
and 1.5 min (QA); confirmation about 1 min. The plan's 2 hours of owner review per lesson is still the unmeasured
bottleneck -- record it during the owner review.

## What the Project Owner does next
1. Read `content/m01-python-fundamentals/m01-l01-variables-and-data-types/lesson.md` and open the notebook once in a
   fresh Google Colab session (needs the real repository for the badge; until then upload the notebook to Colab).
2. If satisfied: run `PYTHONPATH=tools .venv/bin/python -m kb hash-lesson M01-L01`, then add to the M01-L01 evidence
   `owner_review: {by: project-owner, date: '<date>', content_sha256: '<hash>'}` and set `status: owner_review_passed`;
   run `make validate`. If not: set `needs_changes` with `evidence.changes_requested`.
3. Give the lesson to one beta learner with templates/beta-feedback-form.md (no personal data); record
   `beta: {completed_count: 1, last_date: ...}` and `status: beta_completed`.
4. Note for the first commit: lesson status moved brief_draft -> qa_passed within one uncommitted change; CI's
   `check-transitions --strict` (one step at a time) will flag it against the staged base. Either commit the steps
   separately or treat this first commit as the documented exception.

## Open items (unchanged by the pilot)
`OWNER` placeholder (Colab badge, issue config); Actions SHA pinning; CODEOWNERS/branch protection; integration of the
browser runner into lesson pages (Milestone 3); runner untested in Firefox/Safari/screen readers/real phones;
Python 3.10/3.11 untested ("3.10 or newer" claim); quiz explanations format code as plain text (cosmetic).
