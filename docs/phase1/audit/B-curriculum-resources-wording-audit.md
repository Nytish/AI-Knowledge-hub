# Audit B -- curriculum, resources and public wording (P1-AUD-B)

Independent acceptance audit, 2026-11-19. Auditor did not build the artefacts. Read-only: no repo file other than this
report was changed; no index-changing git command was run. Sources: `curriculum/manifest.yaml`, `resources/catalogue.yaml`,
`docs/public/BUILD_PLAN.public.md` (source plan), staged + working-tree files for section 4. Private paths not opened.
Checks used an own script (scratchpad `audB/check.py`, PyYAML, `python -I`), not `tools/kb`. This audit is evidence, not acceptance.

## 1. Curriculum integrity (independent script)

| Check | Expected | Observed | Result |
| --- | --- | --- | --- |
| Modules | 10 | 10 (M00 M01 M02 M03 M04 M05 M05B M06 M07 CX) | PASS |
| Lesson IDs | 58 unique | 58, 58 unique, no duplicates | PASS |
| Outcomes | 61 | 61 unique; all referenced by a lesson; no undefined outcome IDs | PASS |
| `prerequisites` edges | 66 | 66; no dangling targets | PASS |
| `recommended` edges | -- | 1 (M01-L01 -> M00-L01) | info |
| Cycles | none | Kahn: all 58 sorted; DFS (grey/black colouring): no back edge | PASS |
| Roots (no prerequisites) | -- | M00-L01, M01-L01 | info |
| Lessons nothing depends on | -- | M01-L08, M02-L06, M03-L07, M06-L07, M07-L04, CX-L03, CX-L04 (M01-L07 only feeds M01-L08) | see F-04 |
| Transitively redundant edges | -- | M04-L01->M00-L02, M04-L04->M00-L04, M05B-L01->M00-L03, M06-L03->M05B-L03, M07-L03->CX-L01, M07-L04->CX-L01 | harmless (explicit cross-module links) |
| Projects | 8; 3 guided + 5 portfolio | 8; guided 3, portfolio 5; each prerequisite lesson exists | PASS |

Lessons per module, manifest vs public plan table: M00 5/5, M01 8/8, M02 6/6, M03 7/7, M04 7/7, M05 6/6, M05B 4/4,
M06 7/7, M07 4/4, CX 4/4 = 58/58. PASS.

| Project | Module | Title (manifest) | Tier | Prerequisite lessons | Plan title |
| --- | --- | --- | --- | --- | --- |
| PRJ-M01 | M01 | Expense tracker CLI | guided | M01-L08 | same |
| PRJ-M02 | M02 | Clean a real public dataset (e.g. data.gov.in) | guided | M02-L06 | same |
| PRJ-M03 | M03 | Exploratory analysis report | guided | M03-L07 | same |
| PRJ-M04 | M04 | House-price or loan-default model | portfolio | M04-L07 | same |
| PRJ-M05 | M05 | Customer segmentation | portfolio | M05-L06 | same |
| PRJ-M05B | M05B | Digit classifier | portfolio | M05B-L04 | same |
| PRJ-M06 | M06 | RAG chatbot over a free textbook | portfolio | M06-L07 | same |
| PRJ-M07 | M07 | End-to-end project with demo | portfolio | M07-L04 | "End-to-end project, public demo" (wording differs) |

Plan text says "about 58 lessons + 5 projects" while its table lists 8 project cells; D-004/D-015 reconcile this
(5 portfolio = the plan's 5). `docs/PROJECT_VISION.md` line 9 still says "count pending Q1" (stale, F-10).

## 2. Prerequisite sensibility (all 66 edges)

Y = sensible, Q = questionable, N = not needed. "lesson -> prerequisite".

| # | Edge | V | Reason / suggestion |
| --- | --- | --- | --- |
| 1-2 | M00-L02 -> M00-L01; M00-L03 -> M00-L02 | Y | Colab set up in L01; vectors build on algebra |
| 3 | M00-L04 -> M00-L03 | Q | Probability does not need matrices; use M00-L02 |
| 4 | M00-L05 -> M00-L04 | Q | Derivatives do not need probability; use M00-L02 (strict linear chain) |
| 5-7 | M01-L02 -> M01-L01; M01-L03 -> M01-L02; M01-L04 -> M01-L03 | Y | Strings type; slicing on strings; collections progression |
| 8 | M01-L05 -> M01-L04 | Q | Loops need lists (L03), not dicts/sets; acceptable order, edge could be M01-L03 |
| 9-11 | M01-L06 -> M01-L05; M01-L07 -> M01-L06; M01-L08 -> M01-L07 | Y | Functions use control flow; files/errors use functions; reading code uses tracebacks |
| 12 | M02-L01 -> M01-L06 | Q | `import numpy` needs modules (M01-L08); change to M01-L08 so L07/L08 are not skippable |
| 13-14 | M02-L01 -> M00-L03; M02-L02 -> M02-L01 | Y | Arrays = vectors; pandas builds on NumPy (also add M02-L02->M01-L07 files) |
| 15-18 | M02-L03 -> M02-L02; M02-L04 -> M02-L03; M02-L05 -> M02-L04; M02-L06 -> M02-L05 | Y | Inspect->clean->group->merge->SQL JOIN (merge analogue) |
| 19-20 | M03-L01 -> M02-L04; M03-L01 -> M00-L04 | Y | Group stats in pandas; probability -> statistics |
| 21-22 | M03-L02 -> M03-L01; M03-L03 -> M03-L02 | Y | Histograms of distributions; Seaborn built on Matplotlib |
| 23 | M03-L04 -> M03-L03 | Q | Scaling does not need Seaborn; use M03-L01 (+M02-L03) |
| 24-25 | M03-L05 -> M03-L04; M03-L06 -> M03-L05 | Y | Leakage via scaler fit; pipelines wrap split+preprocessing |
| 26 | M03-L07 -> M03-L06 | Q | Storytelling needs plots (M03-L03), not pipelines |
| 27-28 | M04-L01 -> M03-L06; M04-L01 -> M00-L02 | Y | Uses split/pipeline; line equations (redundant, keep explicit) |
| 29-30 | M04-L02 -> M04-L01; M04-L03 -> M04-L02 | Y | Multiple extends simple; GD minimises MSE |
| 31-33 | M04-L03 -> M00-L05; M04-L04 -> M04-L03; M04-L04 -> M00-L04 | Y | Derivatives -> GD; logistic trained by GD; probability -> logistic (redundant) |
| 34 | M04-L05 -> M04-L04 | Q | Trees need classification framing only; OK but not a true dependency |
| 35 | M04-L06 -> M04-L05 | Q | KNN/SVM need distance + scaling (M03-L04, M00-L03), not trees |
| 36 | M04-L07 -> M04-L06 | Q | Metrics need any classifier (M04-L04); L04-L06 are taught before learners can evaluate them (owner may reorder) |
| 37-40 | M05-L01 -> M04-L07; M05-L02 -> M05-L01; M05-L03 -> M05-L02; M05-L04 -> M05-L03 | Y | CV uses metrics; ensembles reduce variance (add explicit M05-L02->M04-L05 trees); boosting after bagging; tune boosting |
| 41 | M05-L05 -> M05-L04 | N | K-means needs distances/scaling (M03-L04, M00-L03), not tuning/imbalance |
| 42 | M05-L06 -> M05-L05 | Q | PCA needs M00-L03 + M03-L04; K-means not required |
| 43-44 | M05B-L01 -> M04-L03; M05B-L01 -> M00-L03 | Y | Perceptron = GD (recommend M04-L04: logistic = one neuron); vectors -> neural nets |
| 45-49 | M05B-L02 -> M05B-L01; M05B-L03 -> M05B-L02; M05B-L04 -> M05B-L03; M06-L01 -> M05B-L04; M06-L02 -> M06-L01 | Y | MLP->PyTorch->embeddings->transformer->foundation models->prompting |
| 50 | M06-L03 -> M06-L02 | Q | Vector DBs do not need prompting |
| 51-52 | M06-L03 -> M05B-L03; M06-L04 -> M06-L03 | Y | Embeddings concept (redundant); RAG needs retrieval |
| 53 | M06-L05 -> M06-L04 | Q | Agents need prompting (M06-L02); RAG optional |
| 54 | M06-L06 -> M06-L05 | Q | Evaluation/safety applies to any LLM use; M06-L02 suffices |
| 55 | M06-L07 -> M06-L06 | Q | Local models need only M06-L01; plan's risk table wants a local path early in case free APIs vanish |
| 56 | M07-L01 -> M05-L06 | Q | Requires PCA but not M05B/M06 (a GenAI capstone lacks M06); acceptable; add `recommended: [CX-L01]` |
| 57-58 | M07-L02 -> M07-L01; M07-L03 -> M07-L02 | Y | Selection after scoping; document what was built |
| 59-62 | M07-L03 -> CX-L01; M07-L03 -> CX-L02; M07-L04 -> M07-L03; M07-L04 -> CX-L01 | Y | Portfolio needs Git (redundant via CX-L02, keep); README writing; deploy after documenting; HF Spaces are git repos (redundant, keep) |
| 63-64 | CX-L01 -> M00-L01; CX-L02 -> CX-L01 | Y | Git reachable early (depth 1); README lives in a repo |
| 65 | CX-L03 -> M05-L01 | Q | Interview prep should also need SQL (M02-L06, otherwise a dead end) and ideally M05-L06 |
| 66 | CX-L04 -> CX-L01 | Y | Add M01-L08 ("reading others' code" is the core skill for contributing) |

Totals: 49 Y, 16 Q, 1 N. Specific questions:
- **Git/README for capstone:** yes -- M07-L03 requires CX-L01 + CX-L02, M07-L04 requires CX-L01. CX-L01 depends only on
  M00-L01 (depth 1), so it is reachable early. M07-L01 does not strictly need Git (scoping), but versioning the capstone
  from day one is good practice: add `recommended: [CX-L01]` rather than a hard prerequisite.
- **Maths links:** derivatives -> gradient descent (M04-L03->M00-L05), probability -> stats/logistic (M03-L01, M04-L04 ->
  M00-L04), vectors -> NumPy/neural nets (M02-L01, M05B-L01 -> M00-L03), algebra -> regression: all present. Missing:
  M00-L03 -> distance-based methods (KNN, K-means, PCA) only transitively.
- **Over-strict chains:** every module is a strict linear chain; edges 3, 4, 23, 26, 35, 41, 42, 50, 53-55 encode order,
  not dependency. Not a defect for a recommended path, but the manifest field is "prerequisites" (F-03).
- **Pilot:** M01-L01 with no prerequisites and `recommended: [M00-L01]` is sensible (pilot must stand alone; any learner
  can start with Python). The lesson must then carry its own 3-line "open in Colab / run locally" instruction.

## 3. Resource catalogue (21 entries; 21 unique IDs; status 12 `verified`, 9 `unverified`)

No live URL was fetched for any entry (hosts blocked; catalogue header says so). Auditor re-fetched the licence sources
on raw.githubusercontent.com: all HTTP 200 with the quoted text, except the Think Python v3 LICENSE (404, as recorded).
Proposed label vocabulary: `licence-source-verified` (licence observed in source repo, hosted URL not fetched),
`url-and-licence-verified`, `unverified`, `needs_recheck`, `dead`. A: account. Lang: all `en`.

| id | URL verification | Licence evidence (observed, where) | Cost/access | A | Suitability (beginner, worldwide) | last_checked | Recommended label |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PYDOCS-TUTORIAL-INTRO | licence-source only (+ page .rst source) | PSF-2.0, CPython Doc/license.rst (re-confirmed) | public docs | no (assumed) | Good go-deeper for M01-L01; terse for absolute beginners | 2026-11-19 | licence-source-verified |
| PY4E-BOOK-CH02 | licence-source only (+ ch.02 source); URL is site root | CC BY-NC-SA 3.0, book3/A0-preface.mkd (re-confirmed) | free (inferred) | not observed | Very good M01-L01 fit | 2026-11-19 | licence-source-verified |
| THINKPYTHON-3E | not fetched (README only) | none found; LICENSE 404 (re-confirmed) | free (inferred) | no (assumed) | Strong candidate; Colab chapters | null | unverified (correct) |
| GOOGLE-PYTHON-CLASS | not fetched | none | not observed | not observed | Assumes prior programming: weak fit | null | unverified (correct) |
| FREECODECAMP-LEARN | not fetched | README: software BSD-3, curriculum "copyright" | not observed | not observed (progress likely needs one) | Course URL not specific | null (but fetched) | unverified; `requires_account: unknown` |
| NUMPY-DOCS | licence-source only (+ page .rst) | BSD-3 repo LICENSE.txt (re-confirmed) | public docs | no (assumed) | Good M02-L01 | 2026-11-19 | licence-source-verified |
| PANDAS-DOCS | licence-source only (+ index.rst) | BSD-3 repo LICENSE (re-confirmed) | public docs | no (assumed) | Good M02-L02 | 2026-11-19 | licence-source-verified |
| SKLEARN-DOCS | licence-source only | BSD-3 COPYING (re-confirmed) | public docs | no (assumed) | User-guide root too broad for beginners; link the pipeline section | 2026-11-19 | licence-source-verified |
| MATPLOTLIB-DOCS | licence-source only (+ pyplot.py) | Matplotlib licence covers "associated documentation" (re-confirmed) | public docs | no (assumed) | Good M03-L02 | 2026-11-19 | licence-source-verified |
| SEABORN-TUTORIAL | licence-source only (+ tutorial.yaml) | BSD-3 LICENSE.md (re-confirmed) | public docs | no (assumed) | Good M03-L03 | 2026-11-19 | licence-source-verified |
| PYTORCH-TUTORIALS | licence-source only (+ intro.py); host unconfirmed | BSD-3, pytorch/tutorials LICENSE (re-confirmed) | public docs | no (assumed) | Good M05B-L02 | 2026-11-19 | licence-source-verified |
| HF-LLM-COURSE | licence-source only (+ chapter1/1.mdx); path unconfirmed | Apache-2.0 LICENSE; "completely free and without ads" (re-confirmed) | free | reading no; Hub exercises yes | Intermediate; ch.1 fine for M05B-L04 | 2026-11-19 | licence-source-verified |
| PDSH | repo README fetched via raw mirror (github.com page not fetched) | README: text CC BY-NC-ND, code MIT (re-confirmed) | free | no | Intermediate, old library versions; link-only correct | 2026-11-19 | licence-source-verified |
| NPTEL | not fetched | none | not observed | not observed | Video-heavy (bandwidth); choose per course | null | unverified (correct) |
| STATQUEST | not fetched | none (licence `unknown`, link-only OK) | not observed | no to watch (assumed) | Good M03/M04 explainer; region/bandwidth caveat | null | unverified (correct) |
| GOOGLE-COLAB | not fetched | none (ToS not observed) | free tier (not observed) | yes (assumed) | Central tool, but conflicts with no-mandatory-account rule; attached to M00-L01 while unverified | null | unverified; keep `lessons` only with no-account alternative |
| DATAGOVIN-OGD | not fetched | none (GODL expected, not observed) | not observed | API key yes, downloads unknown | India-specific; add a global alternative | null | unverified (correct) |
| UCI-ML-REPO | not fetched (client README only) | none; per-dataset | not observed | no (assumed) | Index, not a licensable resource | null (but fetched) | unverified; mark as index |
| SKLEARN-TOY-DATASETS | not fetched (toy_dataset.rst source only) | data licence not observed | bundled with library | no | Excellent offline/no-download fit | null (but fetched) | unverified (licence); access observed |
| OWID-CO2-DATA | repo README via raw mirror | CC BY 4.0 for OWID data; third-party columns differ (re-confirmed) | free | no | Good global dataset | 2026-11-19 | licence-source-verified |
| PALMER-PENGUINS | repo README via raw mirror | CC0 (re-confirmed) | free | no | Good beginner dataset | 2026-11-19 | licence-source-verified; `reuse` should be `redistribute` (CC0 needs no attribution) |

**RES-PY4E-BOOK-CH02 specifically.** Licence observed: yes, in the book source preface (CC BY-NC-SA 3.0 Unported),
re-confirmed today. Live site not fetched. `link-only` is correct and need not stay "pending owner decision": adapting
NC-SA 3.0 text would add a NonCommercial restriction that CC BY-SA 4.0 output cannot carry, and BY-NC-SA is not on the
BY-SA compatibility list; linking needs no licence. The URL is the site root, not chapter 2 (the notes admit this).
`status: verified` overstates what was checked. Exact recommended changes (do not apply without owner/maintainer):
- `status: verified` -> `status: licence-source-verified` (extend schema enum; same for the other 11 `verified` entries).
- add `url_checked: null` and `url_check_method: null` (fill only after a browser/HTTP fetch of `url` itself);
  rename/clarify `last_checked` -> `license_checked: "2026-11-19"` plus `license_source_url:` (the preface file).
- `url:` -> the chapter-2 page, once confirmed in a browser (P1-18); until then keep root and add `url_scope: site-root`.
- `requires_account: false` -> `unknown` (not observed; schema would need to allow null/unknown).
- `notes`: drop "pending an owner decision"; state "link-only: NC licence incompatible with CC BY-SA 4.0".
General: four `unverified` entries had files fetched but `last_checked: null` (THINKPYTHON, FREECODECAMP, UCI, TOY-DATASETS),
so `last_checked` currently means "licence verified on", not "checked on". Manifest lists resources only for M01-L01,
while the catalogue attaches 10 other entries to lessons (one-directional link; acceptable pre-brief, note it).
English-only catalogue for a worldwide audience: record at least one non-English option per module later.

## 4. Benchmark-institution references

Staged (`git grep --cached`) and working tree: 94 matching lines in 9 files; per-file counts identical
(2/4/2/3/31/8/2/4/38). Only working-tree diff among them is an appended D-027 note in `00-PHASE0-REPORT.md`
(no match; line numbers unchanged). No public-facing file (README, NOTICE, content/, public plan, manifest, catalogue)
names the institution; NOTICE.md carries a strong no-affiliation statement. Classes: a syllabus mapping, b factual
reference/attribution, c unnecessary repetition, d potentially misleading. "Name" below = the institution name.

Paths: `phase0/NN` = `docs/phase0/NN-*.md`; `agent-reports/M0-05` = `docs/agent-reports/M0-05-consistency-review.md`.

| File | Line | Excerpt | Class | Recommendation |
| --- | --- | --- | --- | --- |
| MASTER_PROMPT.md | 101 | "references IIT Roorkee programme outcomes as a coverage benchmark" | b | keep (attribution + no-affiliation note in same paragraph) |
| MASTER_PROMPT.md | 352 | "Do not imply IIT Roorkee affiliation or credential equivalence." | b/c | keep (guard rule) |
| agent-reports/M0-05 | 34 | "10 rows (7 IITR + M0, M5B, Career)" | c | "10 rows (7 benchmark + M0, M5B, Career)" |
| agent-reports/M0-05 | 43 | "61 outcomes (29 `iitr-outcome`, 32 `extension`)" | c | "61 outcomes (29 benchmark-origin, 32 extension)" |
| agent-reports/M0-05 | 46 | "Per-module "IITR-mapped" tagging ... the IITR syllabus" | b | keep once as the doc's attribution; append "(benchmark only; no affiliation)" |
| agent-reports/M0-05 | 95 | "nor the IITR syllabus or SVM note" | c | "nor the benchmark syllabus or SVM note" |
| phase0/00 | 15 | "IITR syllabus not provided: 29 outcomes are mapped" | b | "Benchmark syllabus not provided: ..." |
| phase0/00 | 47 | "61 outcomes (29 IITR-named, 32 extension)" | c | "61 outcomes (29 benchmark-named, 32 extension)" |
| phase0/01 | 78 | "Own project name; never imply IITR affiliation/equivalence" | b | keep as the doc's single attribution |
| phase0/01 | 79 | 'not "free IIT Roorkee course"' | c | 'not "free <named institution> course"' |
| phase0/01 | 81 | 'clearly not an IIT credential' | c | 'clearly not an institutional credential' (matches public plan) |
| phase0/02 | 6 | "`iitr-outcome` = named in the plan's "Covers IITR outcomes" column" | c | "`benchmark` = named in the plan's benchmark-outcomes column; `extension` = beyond-benchmark column ..." |
| phase0/02 | 7 | "The IITR syllabus itself is not in this repository" | b | keep as single attribution; add "No affiliation, endorsement or equivalence." |
| phase0/02 | 18-21, 26-29, 31-35, 39-42, 45-48, 56-60, 64-66 (29 rows) | origin cell `iitr-outcome`, "unverified (plan claim)" | a | replace token `iitr-outcome` -> `benchmark` (as in manifest `origin: benchmark`) |
| phase0/03 | 10-14, 16, 17 (7 rows) | origin cell `iitr-mapped` | a/c | `iitr-mapped` -> `benchmark` |
| phase0/03 | 25 | 'IITR modules covered "one-to-one"' | d | 'Benchmark modules with a proposed counterpart (unverified) \| 7 \| Rows 1-7 carry benchmark outcomes = 7' |
| phase0/04 | 27 | "The IITR syllabus is cited but not provided" | b | "The benchmark syllabus ..."; "All `benchmark` mappings are claims" |
| phase0/04 | 55 | "Implied affiliation with IIT Roorkee" | b | keep (risk register; doc's single named reference) |
| phase0/06 | 10 | "No copied IITR slides, videos, notebooks or brochure text" | c | "No copied slides, videos, notebooks or brochure text of the benchmark institution or any other" |
| phase0/06 | 14 | "## Branding and IIT Roorkee" | d | "## Branding and the benchmark institution" |
| phase0/06 | 15 | "Never use the name, logo, or marks of IIT Roorkee/E&ICT" | b | keep (single attribution; it is a prohibition) |
| phase0/06 | 16 | 'Do not publish "covers every IITR outcome" claims' | c | 'Do not publish "covers every outcome of <named programme>" claims' |
| phase0/curriculum-proposal.yaml (historical) | 5 | "(the IITR syllabus is not in the repo)" | b | keep; append "; benchmark only, no affiliation" |
| phase0/curriculum-proposal.yaml (historical) | 22, 36, 48, 61, 74, 96, 109 | "origin: iitr-mapped" | a/c | keep (historical record); header note maps `iitr-*` -> manifest `benchmark` |
| phase0/curriculum-proposal.yaml (historical) | 127 | 'named in the plan's "Covers IITR outcomes" column' | c | keep with same header note (historical) |
| phase0/curriculum-proposal.yaml (historical) | 133-181 (29 lines) | "origin: iitr-outcome, lessons: [...]" | a | keep (historical); do not rewrite superseded data |

**MASTER_PROMPT.md (owner contract):** agents must not edit it. Owner choice before any publication: leave as-is (both lines are prohibitions, not claims), or
neutralise to "a named university certificate programme (identified in the private source plan)" for consistency with
the sanitised public plan (D-017). Recommended: leave as-is now, record the decision in DECISIONS.md before publishing.

No class-d wording asserts affiliation, accreditation or equivalence; the two class-d items are framing risks only.

## Findings

| ID | Sev | Problem | Fix |
| --- | --- | --- | --- |
| F-01 | High | 12 catalogue entries `status: verified` but no hosted URL was fetched (licence-source only) | Rename to `licence-source-verified`; add `url_checked`; browser spot-check before lessons cite them |
| F-02 | Med | RES-PY4E-BOOK-CH02 URL is site root; `requires_account` unobserved; "pending owner decision" unnecessary | Apply section 3 field changes; confirm chapter URL (P1-18) |
| F-03 | Med | 16 prerequisite edges encode sequence, not dependency (strict chains, edges 3,4,8,12,23,26,34-36,41,42,50,53-55,65) | Relax per table, or document that `prerequisites` = recommended path order |
| F-04 | Med | M01-L07/L08, M02-L06, M03-L07 are prerequisites of no lesson (skippable files/modules/SQL) | M02-L01->M01-L08, M02-L02->M01-L07, CX-L03->M02-L06, CX-L04->M01-L08 |
| F-05 | Med | M06-L07 (local models) is last; plan's mitigation for vanishing free APIs needs it early | M06-L07 -> M06-L01 only; reference it from M06-L02 |
| F-06 | Med | Colab entry (account required, unverified) attached to M00-L01 vs no-mandatory-account rule | Keep, but require a no-account path (local/JupyterLite) in M00-L01 brief |
| F-07 | Low | M04-L07 metrics come after three classifiers | Owner may reorder; at least edge M04-L07 -> M04-L04 |
| F-08 | Low | `last_checked` null on 4 entries that were fetched; semantics ambiguous | Split into `license_checked` / `url_checked` |
| F-09 | Low | PALMER-PENGUINS `reuse: redistribute-with-attribution` under CC0 | `redistribute` (+ courtesy citation note) |
| F-10 | Low | PROJECT_VISION.md "count pending Q1" stale after D-004/D-015 | "8 projects (3 guided, 5 portfolio)" |
| F-11 | Low | PRJ-M07 title differs from plan ("public demo"), `public_demo: optional` for capstone though plan metric says every finisher has one | Owner: align title; capstone `public_demo: required` (no-account demo option) |
| F-12 | Low | 94 internal lines repeat "IITR" tokens; 2 framing risks (03:25, 06:14) | Apply section 4 replacements; one attribution per doc |
| F-13 | Info | MASTER_PROMPT names the institution twice (prohibitions) | Owner decides; agents leave as-is |
| F-14 | Info | Catalogue English-only; data.gov.in India-specific | Add non-English / global alternatives later |

## Limitations

- No hosted website (py4e.com, docs.python.org, etc.) was reachable (proxy 403); URL validity, access and account
  needs are unverified by this audit too. Licence checks used raw.githubusercontent.com only.
- Benchmark syllabus itself not available; class (a) mappings are judged for wording only, not correctness.
- The working-tree grep scanned the tree recursively; output from private paths was filtered out and not viewed.
- Pedagogical verdicts are reviewer judgement on titles/outcomes; no lesson content exists beyond the M01-L01 brief.
- `git status`/`git diff` (read-only) were used; no index-changing command was run.
