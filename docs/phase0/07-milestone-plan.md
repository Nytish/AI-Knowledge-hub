# Rebaselined milestone plan (Milestone 0, deliverable L)

**Why rebaselined.** The plan's dates (start Oct 5 2026; setup Oct 5-25; first lesson Nov 1; Foundations+Python Feb 2027; v1.0 Jan 2028) are historical: today is 2026-11-19 and nothing past planning exists. Dates below assume **approval around 2026-11-23** and the plan's **4 hrs/week** (Q2). They are estimates, not commitments; the pilot (Milestone 2) is the first time the 1-lesson-per-week assumption is measured, and the schedule is re-estimated then.

| MP milestone | Window (4 hrs/wk) | Exit criteria (summary) | Gate |
|---|---|---|---|
| 0 Discovery & architecture | done by 2026-11-19 (this phase) | Deliverables A-M reviewed | **Owner approval** |
| 1 Content production foundation | 2026-11-23 -> 2026-12-18 (4 wks) | Schemas, manifest, templates, validators pass on fixtures; no lessons | Owner review of engine |
| 2 Pilot content workflow (M01-L01) | 2026-12-21 -> 2027-01-22 (~5 wks, holiday buffer; beta async) | Pilot passes all gates incl. independent review, owner review, 1+ beta learner; timings recorded | **Owner approval of pilot brief before drafting; approval of result** |
| 3 Website prototype & integration | 2027-01-25 -> 2027-02-26 (~5 wks) | Framework ADR with measurements; pilot renders; search, a11y, mobile, Colab link, PDF spike | ADR approval |
| 4 Automation & release workflow | 2027-03-01 -> 2027-03-26 (~4 wks) | Changed-file CI, scheduled full run, PDF build, protected deploy | **Owner approval for first deploy** |
| 5 Foundations + Python release | 2027-03-29 -> ~2027-07-09 (13 lessons + M01 project at ~1/wk, minus the pilot lesson) | M00 + M01 published incrementally after gates | Owner approval per release |
| 6 Remaining curriculum | ~2027-07 -> ~2028-08 (45 lessons + 7 more projects at ~1.5 wks each) | module-by-module releases | Owner approval per release |
| 7 Beta programme | overlaps 5-6 from first release | metrics collected with real data; targets not claimed without data | Owner |
| 8 v1.0 | ~2028-09 | complete approved curriculum, capstone, docs, contribution process | **Owner approval** |

### Scenarios
Rate assumptions (mine, not in the plan): 1 lesson/wk at 4 hrs/wk, 2 at 8 hrs/wk; 1.5 wks per project at 4 hrs/wk (0.75 at 8); ~4 months of engine/pilot/site/CI setup first; ~7 weeks lost to the expired start. The pilot will replace these with measured numbers.

| Scenario | Lessons/week | Estimated Foundations+Python live | Estimated v1.0 |
|---|---|---|---|
| Plan baseline (4 hrs/wk) | 1 | ~Jul 2027 | ~Sep 2028 |
| 8 hrs/wk or 2-3 co-authors/reviewers | ~2 | ~May 2027 | ~Dec 2027-Jan 2028 |

The plan's own upside ("roughly mid-2027") assumed the Oct 2026 start and no engine-first/pilot phases; rebaselined, the same upside is Dec 2027-Jan 2028.

**Why later than the plan:** (1) start slipped ~7 weeks; (2) the 58 lessons plus 8 projects need ~70 owner-weeks even before reviews slip; (3) the plan implied a few weeks of setup, whereas engine-first + pilot + website + CI is ~4 months of the owner's reviewing time; (4) module quizzes add effort. **Mitigation:** earlier first public content is possible if you decide to ship the pilot and M00 as a minimal static site at the Milestone 3/4 boundary, and if reviewers are recruited.

**Assumptions to be revalidated at each gate:** owner time; Colab and GitHub Pages policies; Module 6 tool tiers; beta cohort availability.
