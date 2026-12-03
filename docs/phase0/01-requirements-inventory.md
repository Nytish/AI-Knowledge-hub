# Requirements inventory (Milestone 0, deliverable B)

Sources: **BP** = `docs/inputs/BUILD_PLAN.md` (educational requirements, dated Sep 28, 2026); **MP** = `MASTER_PROMPT.md` V2.1 (engineering contract). Status: `accepted` = carried into the project as written; `refined` = MP/Phase 0 tightens it; `conflict` = see `04-gaps-risks-questions.md`; `deferred` = not v1.

Outcome-level traceability (61 learning outcomes to lessons) is in `02-traceability-matrix.md`. This file covers all other requirements.

## Vision and principles
| ID | Requirement | Source | Status |
|---|---|---|---|
| R-V01 | Free forever, no login wall to read/learn | BP Vision; MP s0, s1 | accepted |
| R-V02 | Content CC BY-SA 4.0; code MIT | BP Vision; MP s0 | refined (compatibility and attribution checks required; see governance) |
| R-V03 | Zero background assumed; Module 0 teaches maths/computer basics | BP Vision | accepted |
| R-V04 | Every lesson opens in Colab in one click; nothing to install | BP Vision | refined (MP s3: phone-only is an aspiration; be honest about notebook editing on phones) |
| R-V05 | Learn by doing: runnable code, graded exercises, small project | BP Vision | accepted (project count conflicts, Q1) |
| R-V06 | Hybrid: text + notebooks first; short videos only where needed | BP Vision; MP s1 | accepted (videos deferred to Jan-Apr 2028 per BP; only if beta data supports) |
| R-V07 | Sustainable pace: 4 hrs/week, Claude drafts, owner reviews | BP Vision, Workflow | accepted, availability to be reconfirmed (Q2) |
| R-V08 | Audience worldwide; keep Indian examples, add global ones | MP s3 | refined; BP says "one real Indian context example" per lesson (Q7) |
| R-V09 | CPU-first; GPU optional and marked; low bandwidth/low-cost device aware | MP s1 | new (MP) |
| R-V10 | No compulsory paid API/subscription/cloud service | MP s0, s8; BP Platform | accepted |
| R-V11 | No unnecessary learner personal data; no mandatory registration | MP s0, s11 | new (MP) |

## Lesson standard (BP "Lesson quality standard"; MP s7)
| ID | Requirement | Status |
|---|---|---|
| R-L01 | Fixed template for all lessons; 45-90 minutes learner time | accepted |
| R-L02 | 3 measurable goals, mapped to the syllabus outcome | accepted |
| R-L03 | Why it matters: one real context example (BP: Indian) | accepted / Q7 |
| R-L04 | Intuition first: plain language + diagram before formulas | accepted |
| R-L05 | Worked example in an "Open in Colab" notebook | accepted |
| R-L06 | Exercises at 3 levels (warm-up, practice, challenge) with `assert` auto-checks | accepted; MP adds that checks are themselves tested |
| R-L07 | 3-5 common mistakes with fixes | accepted |
| R-L08 | 5-question quiz | accepted |
| R-L09 | "Go deeper": 2-3 free resources (NPTEL, scikit-learn docs, StatQuest) | refined: free-to-access is not open-licensed; label cost/licence category |
| R-L10 | Video only for concepts flagged hard in beta | accepted |
| R-L11 | Definition of done (BP): notebook runs fresh in Colab; owner accuracy review; one beta learner completed | refined (MP s7 adds: independent educational review, tested exercises/quiz answers, resources/attribution checked) |

## Platform and tech (BP "Platform and tech stack"; MP s8)
| ID | Requirement | Status |
|---|---|---|
| R-P01 | One public GitHub repo (Markdown + .ipynb) as source of truth | accepted; creating the public repo is out of scope until approved |
| R-P02 | Website: Jupyter Book or MkDocs Material on GitHub Pages | open: choose by evidence (ADR-0002, prototype in Milestone 3 / optional spike) |
| R-P03 | Colab badge per notebook | accepted |
| R-P04 | GitHub Actions executes notebooks on change | refined: changed-file on PRs plus scheduled full run (MP s10) vs BP "every notebook on each change" (Q6) |
| R-P05 | GitHub Discussions via Giscus + Discord/Telegram | refined: Discussions first; external chat optional (privacy, Q4) |
| R-P06 | Videos on YouTube playlist | deferred (later phase) |
| R-P07 | Module 6: free API tiers (Gemini, Groq) + small open models (Ollama/Colab); verify limits before writing | accepted; MP: always a no-key/local path |
| R-P08 | Downloadable PDF per module for offline use | accepted ("where feasible", MP s8) |
| R-P09 | Running cost EUR 0; optional ~EUR 10/yr domain | domain purchase = external commitment, owner-gated |
| R-P10 | No database, backend, auth, payments or analytics without demonstrated need and approval | new (MP s8) |

## Workflow (BP "Production workflow")
| ID | Requirement | Status |
|---|---|---|
| R-W01 | Per-lesson pipeline: brief (15 min) -> draft -> automatic run -> review (2 hrs) -> beta (async) -> publish (15 min) | accepted; MP inserts an independent educational review (agent) before owner review |
| R-W02 | Reusable "lesson-writer" skill for consistent style | accepted; feasibility to confirm in Milestone 1 (see AGENT_ROLES) |
| R-W03 | Weekly 4-hour split: plan 30m / review 2h / fix 1h / community 30m | accepted (to be calibrated by pilot timing) |
| R-W04 | Human review of every lesson is non-negotiable | accepted; strengthened in MP s0, s7 |

## Timeline (BP "Timeline and milestones", "Next 4 weeks")
| ID | Requirement | Status |
|---|---|---|
| R-T01 | Start Oct 5 2026; Foundations+Python live Feb 2027; v1.0 Jan 2028 | **expired** (today 2026-11-19); rebaselined in `07-milestone-plan.md` |
| R-T02 | "Next 4 weeks" tasks (Oct 11-Nov 1 2026): name/org/repo, licences, scaffold, template, pilot, beta recruits, ship M0-L1 by Nov 1 | **expired**; remapped into Milestones 1-5 |
| R-T03 | Pilot lesson = M1 variables and data types | accepted (MP s6) |

## Measures (BP "Measuring quality and outcomes")
| ID | Metric | Target | Status |
|---|---|---|---|
| R-Q01 | Lesson clarity (1-5 + stuck form) | avg >= 4.2; <3.5 gets rewritten | accepted; needs a feedback mechanism that avoids mandatory PII |
| R-Q02 | Learning gain (same 10-question quiz pre/post per module) | +30 points avg | accepted; 10-question pre/post instruments per module are an extra authoring cost not in the lesson budget |
| R-Q03 | Completion (beta learners finishing module) | >= 60% | accepted; MP: never claim targets met without data |
| R-Q04 | Portfolio output | every finisher has capstone with public demo + README | refined: MP s11 forbids requiring public portfolios; offer a privacy-preserving alternative (Q3) |
| R-Q05 | Accuracy | reported errors fixed within 2 weeks | accepted |

## Branding, legal, risks (BP "Reach, branding cautions and risks")
| ID | Requirement | Status |
|---|---|---|
| R-G01 | Own project name; never imply IITR affiliation/equivalence | accepted; MP s2, s11 |
| R-G02 | Say "covers topics of typical university AI/ML certificate programs", not "free `<named institution>` course" | accepted: governs all public wording |
| R-G03 | Write all content originally; do not copy their slides, videos, brochure | accepted |
| R-G04 | Only a self-branded "certificate of completion", clearly not an institutional credential | open (Q3): conflicts with no-registration / no-PII unless designed carefully |
| R-G05 | Owner's private pre-launch check (details only in the private plan) | owner-only; not an AI task (Q5) |
| R-G06 | Reach: NGOs, college clubs, LinkedIn/Reddit, GitHub topics/awesome-lists; Hindi later | external commitments/outreach: owner-gated; Hindi deferred (v2) |
| R-G07 | Risk mitigations (burnout, LLM errors, stale Module 6, API tier changes, learner dropout) | accepted; carried into `04-gaps-risks-questions.md` |
| R-G08 | Out of scope v1: Spark, Hadoop, Tableau | accepted (v2 candidates) |

## Master-prompt engineering requirements (MP)
| ID | Requirement | Where addressed |
|---|---|---|
| R-E01 | Content production engine before the full website (s6, s12) | ARCHITECTURE, milestone plan |
| R-E02 | Persistent repository state; context handoff; task board (s5) | AGENT_ROLES, CONTEXT_HANDOFF, TASK_BOARD |
| R-E03 | Machine-readable curriculum manifest, stable IDs, validation (s9) | ARCHITECTURE s4, `curriculum-proposal.yaml` |
| R-E04 | CI: curriculum, resource, notebook, website checks; changed-file on PRs; deploy gated (s10) | QUALITY_GATES |
| R-E05 | Resource catalogue with cost/licence/verification fields (s4 Agent 2) | ARCHITECTURE s5 |
| R-E06 | Accessibility: keyboard, alt text, contrast, semantic headings, responsive (s11) | QUALITY_GATES, governance |
| R-E07 | No publishing, pushing, public repo, purchases, destructive ops in Phase 0 (s14) | honoured; see report |
