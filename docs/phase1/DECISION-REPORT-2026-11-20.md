# Decision report -- C2, C3, prerequisite mapping (2026-11-20)

Status: Phase 0 and Phase 1 accepted (D-032). Pilot brief M01-L01: **draft** (not approved). Milestone 2: **not
authorised**. Staged snapshot unchanged (index tree c5488b15); all new work unstaged; nothing committed or pushed;
private plan unchanged.

## 1. C2 -- pilot resources: waiting for your browser check
Sheet: `docs/phase1/verification/C2-pilot-resources.md` (fields for URL, opens, destination/chapter, payment, account,
beginner suitability, licence). Browser columns are empty on purpose: the build environment cannot open these sites,
and a licence check is not proof of access.

| Resource | URL to check | Licence (already confirmed from source) | Open issue |
|---|---|---|---|
| Python Tutorial, "An Informal Introduction" | https://docs.python.org/3/tutorial/introduction.html | PSF-2.0 (adaptable with attribution; we only link) | none known |
| Python for Everybody, ch. 2 | catalogue has site root https://www.py4e.com/ ; candidate chapter URL https://www.py4e.com/html3/02-variables is **an unconfirmed guess** | CC BY-NC-SA 3.0 -> **link only** | find the real chapter URL |

**Decision needed:** complete the sheet (or name who will). If a page fails, I will propose a replacement.

## 2. C3 -- access policy and browser runner
Policy adopted (D-034) and written into the brief: (1) read/learn with no account or install; (2) run exercises in the
browser with no account; (3) optional Colab/local.

Prototype: `prototypes/browser-runner/` (Pyodide 314.0.7 / Python 3.14, self-hosted; runtime in git-ignored `vendor/`).
Evidence: `docs/phase1/C3-browser-runner-investigation.md`; headless-Chromium test re-run by the coordinator: **ALL PASSED**.

| Requirement | Result |
|---|---|
| No mandatory login / no API key | met |
| No server-side execution of learner code | met: static files only; all 22 requests to the same local server, none to third parties |
| Pilot exercises | warm-up, practice, challenge: each check fails on the `...` starter, passes on a solution |
| Errors and runaway code | `"5"+3` shows a readable TypeError; `while True: pass` stopped at about 5 s, runner recovers; Stop button works |
| Clear limitations shown | yes (browser-only, download size, stdlib only, no `input()`, timeout) |
| Accessibility smoke | keyboard order, labelled code box, aria-live output, no horizontal scroll at 320px (no screen-reader test) |
| First-use download | **13.5 MB uncompressed** (about 6.4 MB compressed, estimated, not measured) vs the 500 KB page budget |
| Speed (local machine, no throttling) | ready in 2.2 s; first run 69 ms |
| Full ML curriculum | **not claimed**: NumPy/pandas/scikit-learn exist for Pyodide but are untested; PyTorch is not available |

**Recommendation: conditional GO for level 2 in the pilot**, with these conditions before learners use it:
load the runtime only when the learner clicks Run; serve compressed + cached and measure on a throttled mid-range phone;
add Pyodide's MPL-2.0 licence text to NOTICE and checksum vendored files; CI (Python 3.12) stays the authority.
**Decisions needed:** (a) accept the runner as an opt-in exception to the 500 KB budget (reading pages keep the budget);
(b) approve the conditions above as Milestone 2/3 tasks.

## 3. Prerequisite mapping (66 -> 75 links)
Table of all 18 lessons with existing/proposed prerequisites, justification and project impact:
`docs/phase1/proposals/P1-26-prerequisite-refinements.md` (revision 2). Manifest **not** changed; dry run PASS, no cycles.
Revision 2 fixes a flaw found during impact analysis: projects pointed only at their module's last lesson, so relaxing
the chains would have shrunk project readiness (PRJ-M05: 34 -> 19 lessons). Now each project requires all lessons of
its module; readiness changes are small (e.g. PRJ-M07 40 -> 38, PRJ-M02 15 -> 17).
**Decisions needed:** approve the mapping, plus three questions in the proposal: add M03-L07 (charts) as a prerequisite
of the portfolio projects (recommended); KNN/SVM and K-means no longer required before the capstone; 10 lessons with no
dependants (stay in the recommended path).

## 4. What happens after your answers
C2 sheet complete -> catalogue updated to `url-and-licence-verified` -> brief finalised -> presented to you for
approval (C5). Lesson drafting only after your separate Milestone 2 authorisation (C6).
