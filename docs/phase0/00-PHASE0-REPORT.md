# Phase 0 report -- Milestone 0: Discovery and architecture

Date: 2026-11-19. Status: **approved 2026-11-19 under the owner's delegated authority after validation and privacy checks passed (D-014).** Owner answers to Q1-Q10 are in docs/DECISIONS.md.

## 1. Objective and sources
Analyse `docs/inputs/BUILD_PLAN.md` (original, unchanged, sha256 `a1956d79...3575b`) under `MASTER_PROMPT.md` V2.1 and design the engine-first approach.

## 2. Executive analysis (deliverable A)
The plan is coherent and unusually well-specified for educational design (fixed lesson template, DoD, metrics, risks). Its weakest points are not curriculum but **capacity and process**: one reviewer at 4 hrs/week, expired dates, and a few contradictions with the master contract. Your recommendation fits: the lesson template, review checklist, exercise checks and validation are the real product; a site only renders them. Proposed priority: *schema + validators + templates -> pilot M01-L01 -> site spike -> CI/release -> scale lessons module by module.*

## 3. Key findings
1. **Lessons reconcile exactly:** the plan's per-module counts sum to 58.
2. **Projects do not:** plan says 5; its table lists **8** (Q1).
3. **All dates expired** (plan starts Oct 5 2026; today Nov 19). Rebaseline at 4 hrs/week: Foundations+Python ~Jul 2027, v1.0 ~Sep 2028; ~Dec 2027-Jan 2028 with 8 hrs/week or co-reviewers (the plan's "mid-2027" upside assumed the old start and no engine-first phases). Estimates, to be recalibrated by the pilot.
4. **Benchmark syllabus not provided:** 29 outcomes are mapped "per the plan", all marked *unverified*; no public claim of coverage should be made.
5. **Contradictions with the master contract needing your call:** CI scope (Q6), Indian-example requirement vs global audience (Q7), certificate/public portfolio vs no-PII (Q3), external chat (Q4).
6. **Privacy:** the original build plan contains private owner details; it stays private and untracked, and a sanitised public version is used instead (Q5, decided).
7. **Sequencing issues:** Git needed before it is taught (CX-L01 vs M07), pilot depends on Colab primer, embeddings appear twice, two lessons likely exceed 90 min.
8. **Environment limits:** no git remote, GitHub MCP down, Colab unreachable -> CI/Pages/Colab behaviour is unproven; PyPI reachable so a site spike is feasible later.

## 4. Deliverable map (MP s12)
| | Deliverable | Document |
|---|---|---|
| A | Executive analysis | this report |
| B | Requirements and traceability | `01-requirements-inventory.md`, `02-traceability-matrix.md` |
| C | Curriculum inventory + reconciliation | `03-curriculum-inventory.md`, `curriculum-proposal.yaml` |
| D | Gaps, ambiguities, dependencies, risks | `04-gaps-risks-questions.md` |
| E | Multi-agent design + capability assessment | `../AGENT_ROLES.md` |
| F | Context and persistent state | `../AGENT_ROLES.md` s4, `../CONTEXT_HANDOFF.md`, root `CLAUDE.md` |
| G | Content production engine | `../ARCHITECTURE.md` s2-5 |
| H | Website/technology comparison + prototype recommendation | `05-technology-comparison.md`, ADR-0002 |
| I | Repository structure | `../ARCHITECTURE.md` s6 |
| J | CI/CD and quality gates | `../QUALITY_GATES.md` |
| K | Licensing, privacy, security, accessibility | `06-governance.md` |
| L | Rebaselined milestone plan | `07-milestone-plan.md` |
| M | Phase 1 task breakdown | `../TASK_BOARD.md` (P1-01..P1-15) |

## 5. Agent contributions
Orchestrator authored all deliverables. One independent review subagent (task M0-05) checked consistency against the build plan; its report is `docs/agent-reports/M0-05-consistency-review.md` and its outcome is in s5a.

### 5a. M0-05 outcome
Verdict: plan facts accurate, no High findings, no topic missing/invented, all A-M present, plan hash intact. 11 Med/Low findings, all addressed in this revision: D-ID mapping fixed (Q3-Q9; Q10 under D-003), stale README fixed, scenario text now explains the divergence from the plan's "mid-2027" upside and lists the rate assumptions, "outcomes" wording corrected to "topics" for two dense lessons, M07 public-demo footnote (Q3), gap IDs renamed GAP-n (no clash with gates G0-G3), MkDocs status wording, capability table wording unified, D-002 citation.
Unflagged defaults the reviewer asked to be confirmed (proposals, not approved): 500 KB page budget, WCAG 2.2 AA, two misses before `dead`, DCO vs CONTRIBUTING, lifecycle status names.

## 6. Checks actually run
- `cmp` of saved plan vs upload: identical. sha256 recorded.
- Script check of `curriculum-proposal.yaml`: 10 modules, 58 unique lessons, per-module counts equal plan counts, 61 outcomes (29 benchmark-named, 32 extension), no unmapped lessons, 8 module projects.
- Environment probes: Python 3.13, Node 22, git 2.43, PyYAML; PyPI 200; github.com 400; Colab unreachable.
- Not run (cannot be here): GitHub Actions, Pages, Colab, any notebook, any site build, any accessibility scan.

## 7. Known limitations
Technology comparison is analytical, not measured. Lesson titles are my allocation. Timeline is an estimate. Review of a plan by the same agent that wrote the analysis is partly mitigated by the independent reviewer but is not a human review.

## 8. Decisions requested
Q1-Q10 in `04-gaps-risks-questions.md`. Highest impact: **Q1** (5 vs 8 projects), **Q2** (weekly hours / start date), **Q5** (private info before any public repo), **Q3** (certificate/portfolio), **Q6** (CI scope).

## 9. Recommended Phase 1 sequence (details: `../TASK_BOARD.md`)
1. Record decisions (P1-01). 2. Scaffold repo locally, licences (P1-02). 3. Schemas (P1-03). 4. In parallel: manifest, templates, exercise conventions, resource catalogue (P1-04, 06, 07, 08). 5. Validators + tests (P1-05, 09, 10). 6. Lesson-writer skill + CI workflow files, local dry run (P1-11, 12). 7. Contributor guide (P1-13). 8. **Pilot brief only** (P1-14) for your approval. 9. Report and stop (P1-15). Exit: validators pass on good and bad fixtures; no lesson text, no website, no push.

## 10. Approval
Approved under delegated authority (D-014). Milestone 1 proceeded; see docs/PROGRESS.md.

**Correction (D-027, appended 2026-11-19):** the status above is withdrawn. Phase 0 is completed and **awaiting explicit owner acceptance**.
