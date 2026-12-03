# V3 resume workflow (from 2026-11-30)

Topology: hierarchical. Coordinator = orchestrator session (integrates manifest/catalogue, gates, commits, decisions).
Max 3 agents at once (keeps under the 5-hour usage window). Model tiers (D-060):
| Role | Model | Why |
|---|---|---|
| Lesson author / revision author | **Sonnet** | biggest volume; quality protected by independent review below |
| Educational reviewer | **Opus** | the quality gate: finds teaching defects automated checks miss |
| Technical QA, confirmation, resource verification, integration | Sonnet | execution-heavy, rule-based |

## Per-module pipeline (unchanged quality gates)
1. Author (Sonnet) -> 3-4 lessons per run, AUTHOR-WORK-ORDER.md incl. "Lessons learned".
2. Gate (coordinator script, no model): validate-lessons + notebook execution + exercise proof -> `checks_passed`.
3. Educational review (Opus) + Technical QA (Sonnet), in parallel, read-only.
4. Revision (Sonnet, different agent from the author when practical).
5. Confirmation (Sonnet, independent) -> coordinator re-gates and records evidence -> `qa_passed` -> commit.

## Order of work
| Wave | Runs | Work |
|---|---|---|
| 1 | 3 | M02 revision (resume) - M03-L01..L04 author (resume) - CX + M07-L03/L04 author (resume) |
| 2 | ~5 | M02 confirmation - M03-L05..L07 author (resume) - M04 authors (2) - M03 reviews |
| 3 | ~8 | M05 + M05B authors - M07-L01/L02 author - M04 reviews - CX/M07 reviews |
| 4 | ~8 | M05/M05B reviews - revisions and confirmations for M03, M04, M05/M05B, CX/M07 |
| 5 | ~5 | Projects: 3 guided + 5 portfolio incl. capstone (brief, rubric, starter + reference notebook), review, revision, confirmation |
| 6 | ~3 | Website integration (all 58 lessons + projects), PDFs, offline bundle, accessibility/performance/security tests; sitegen follow-up D-059 |
| 7 | ~2 | Final independent audit, release-candidate tag, backup + verification, final report |
Total ~34 runs. Throughput observed: ~10-12 runs per 5-hour window -> about 3 windows if limits allow.

## Never done by agents (human gates)
Owner review of lessons, beta learners, repository creation, push, Pages deployment, publication.

## Resume after an interruption
Coordinator reads docs/CONTEXT_HANDOFF.md, commits saved work, resumes interrupted agents by SendMessage (their
context is preserved), then continues the wave table.
