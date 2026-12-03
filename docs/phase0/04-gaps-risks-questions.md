# Gaps, ambiguities, dependencies, risks and open questions (Milestone 0, deliverable D)

## 1. Questions for the owner

**All Q1-Q10 were decided by the owner on 2026-11-19; see docs/DECISIONS.md D-003..D-013. The recommendations below are kept as the Phase 0 record.**

| # | Question | Evidence | Recommendation |
|---|---|---|---|
| Q1 | **Projects: 5 or 8?** BP says "5 projects"; its table lists 8. | `03-curriculum-inventory.md` s2 | Option A: 8 projects (7 mini + capstone); budget time for them. |
| Q2 | **Availability and start date.** BP assumes 4 hrs/week and a start of Oct 5. All dates have passed (today 2026-11-19). What is your weekly time now, and is Phase 1 starting the week of 2026-11-23? | BP Timeline; `07-milestone-plan.md` | Plan on 4 hrs/week as baseline; show 8 hrs/week as an upside scenario. |
| Q3 | **Certificate of completion vs "no registration / no PII"; portfolio vs "no public portfolios required".** A certificate needs an identity; the BP outcome target says every finisher has a *public* demo. | BP Branding; BP Measures; MP s0, s11 | Defer the certificate beyond v1.0 (decide at Milestone 7). Make a public demo recommended, with a private alternative (local README + screenshots/video). |
| Q4 | **External chat (Discord/Telegram).** Collects accounts and personal info on third-party platforms. | BP Platform; MP s11 | GitHub Discussions only for v1; external chat optional later, owner-run, clearly marked. |
| Q5 | **Private information in the build plan.** `docs/inputs/BUILD_PLAN.md` contains private owner details. The repo is intended to become public. MP s0 requires keeping the plan unchanged. | BP Branding, Next 4 weeks | Keep the repo private until you decide. Before any publication, either keep `docs/inputs/` out of the public tree (private archive) or publish a separately-maintained redacted copy. **Owner decision; I have not changed the file.** The employment-contract check itself must be done by you. |
| Q6 | **CI scope conflict.** BP: Actions executes "every notebook on each change". MP s10: changed-file validation on PRs plus scheduled full runs. | BP Platform; MP s10 | Follow MP (cheaper, faster), with a scheduled full run weekly and before every release. Confirm. |
| Q7 | **Context-example conflict.** BP requires "one real Indian context example" per lesson; MP asks for a global audience with Indian examples retained plus global ones. | BP Lesson std 2; MP s3 | Each lesson has one primary context example. Across a module, India-context and globally-neutral examples are balanced and recorded in the brief; no lesson is forced to use an India-specific example when a global one teaches better. Confirm. |
| Q8 | **Pilot lesson dependency.** M01-L01 (pilot) assumes Colab familiarity taught in M00-L01. | `03-curriculum-inventory.md` s4.2 | Include a short self-contained Colab primer in the pilot brief. |
| Q9 | **Licence of public datasets** (e.g. data.gov.in used in the M02 project) and other third-party content must be verified before use. | BP Lesson/Platform; MP s11 | Resource Researcher verifies before the relevant lesson brief; nothing assumed. |
| Q10 | **Framework choice** (Jupyter Book vs MkDocs Material) and whether a spike is needed in Phase 1. | `05-technology-comparison.md` | Make a 1-day spike part of Milestone 3, not Phase 1; Phase 1 content schemas are framework-neutral. |

Items needing no decision but recorded: videos deferred to Jan-Apr 2028 (BP); Hindi translations deferred (v2); optional domain purchase is an external commitment and stays owner-gated; GitHub org/repo naming and creation deferred (BP "by Oct 11" is expired; MP forbids creating a public repo in Phase 0).

## 2. Gaps and ambiguities in the source plan

| ID | Gap | Impact | Handling |
|---|---|---|---|
| GAP-1 | No lesson-level table (titles, objectives, prerequisites) | Cannot trace outcomes to lessons from the source alone | Proposed allocation in `curriculum-proposal.yaml`; owner approval required |
| GAP-2 | The benchmark syllabus is cited but not provided; "covers every outcome" and "SVM listed on page but not syllabus" are unverifiable here | All `benchmark` mappings are claims | Marked `unverified`; **owner may supply the syllabus** or accept the claims as the plan's own. Public text avoids coverage claims (BP s"Branding") |
| GAP-3 | Learner prerequisites per lesson absent | Needed for validation graph | Added at brief stage; edges from `03` s4 |
| GAP-4 | Difficulty scale, per-lesson time basis, dataset list absent | Needed for schema | Defined in Milestone 1 (schema), dataset list per lesson brief |
| GAP-5 | "Beta learner completed" DoD but no feedback instrument, consent, or storage defined | Privacy and R-Q01..03 measurability | Phase 1 defines a minimal no-PII feedback form spec (e.g. GitHub issue form or anonymous form); no analytics added (MP s8) |
| GAP-6 | Pre/post 10-question module quizzes (R-Q02) are not in the lesson template or the effort budget | Hidden authoring cost: 10 instruments x 10 modules | Add as module-level assessment artefact in schema; schedule at module release |
| GAP-7 | The plan says GitHub org "register ... by Oct 11"; MP forbids public repo/commitments in Phase 0 | Expired and gated | Deferred to a later approved milestone |
| GAP-8 | No definition of "portfolio-grade" or project rubric | Quality and R-Q04 | Project brief + rubric templates in Milestone 1 |
| GAP-9 | Plan implies the owner is the single subject-matter reviewer | Single point of failure; burnout is the plan's top risk | Recommend recruiting 1-2 volunteer reviewers after pilot; independent agent review is a check, not a substitute |
| GAP-10 | Colab is not reachable from this environment (HTTP 000) | Cannot test Colab links/execution here | Notebook QA runs in a pinned CI environment that mimics Colab; "fresh Colab" is a manual owner/beta check recorded in the release checklist |

## 3. Dependencies

1. Phase 1 content engine -> pilot lesson -> website integration -> release automation -> content scale-out (MP s12).
2. Owner review time is the system's bottleneck (2 hrs/lesson): agents can pipeline drafts but cannot make review faster.
3. Pilot must precede any bulk drafting: it calibrates the 1-lesson-per-week assumption.
4. Prerequisite edges: `03-curriculum-inventory.md` s4.
5. External: GitHub (Actions, Pages, Discussions), Colab, PyPI, third-party free tiers (Module 6), Hugging Face (M07-L04).

## 4. Risks

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| K1 | Owner burnout / single reviewer (BP risk) | High | High | Ship per module; recruit co-reviewers; rebaselined, honest schedule | Owner |
| K2 | LLM-drafted technical errors | High | High | Independent review, executed notebooks, tested answers, owner review, beta (no auto-approval) | QA, Reviewer |
| K3 | Over-building the website before content is proven | Medium | High | Content engine first (MP s6); website after pilot validation | Orchestrator |
| K4 | Colab/Python-library drift breaks notebooks | High | Medium | Pinned versions, weekly scheduled full run, Colab-compat check, release checklist | DevOps/QA |
| K5 | GenAI module staleness; free tier changes | High | Medium | Stable-concept vs current-tools split; 6-month review; local open-model path; verification dates | Resource Researcher |
| K6 | Licence/attribution error in a resource or dataset | Medium | High | Resource catalogue fields; "free is not open" rule; governance review before release | Governance |
| K7 | Implied affiliation with IIT Roorkee | Low | High | Wording rules (R-G02); public-text review gate; no use of marks | Governance |
| K8 | Private owner details exposed via public repo | Medium | Medium | Q5 decision before publication; secret scan | Owner/Governance |
| K9 | Mobile/low-bandwidth/accessibility fails | Medium | Medium | Accessibility gates; budgets for page weight; honest notes on phone limitations | Platform/Auditor |
| K10 | Schedule slip from projects (8 vs 5) and 10-question module assessments | High | Medium | Q1/GAP-6 decisions; calibrate after pilot | Orchestrator |
| K11 | Too much agent infrastructure vs value | Medium | Medium | MP s4/s5: only supported mechanisms; no pretend frameworks; no extra context tooling in Phase 0 | Orchestrator |
| K12 | Learner dropout (BP) | High | Medium | Discussions, study-group template, peer review of projects (post-launch) | Owner |
