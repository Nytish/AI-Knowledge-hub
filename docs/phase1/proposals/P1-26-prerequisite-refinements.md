# P1-26 Prerequisite refinements -- APPLIED 2026-11-20 (D-040, delegated decision; Q1 yes: M03-L07 added to portfolio projects; Q2, Q3 accepted)

Revision 2 (2026-11-20). Owner supports 66 -> 75 links in principle (D-036). The manifest is unchanged until this
mapping is approved. Source: Audit B s2. Meaning change: `prerequisites` = what a lesson truly depends on; the module
order in the manifest stays the recommended learning path.

**Revision 2 change found during impact analysis:** projects listed only their module's *last* lesson, which implied
the whole module only because modules were strict chains. Relaxing the chains would have silently shrunk project
readiness (e.g. PRJ-M05 from 34 to 19 required lessons; PRJ-M03 would no longer require scaling, splits or
pipelines). Revision 2 therefore makes **each module project require every lesson of its module**.

Dry run (`PYTHONPATH=tools .venv/bin/python docs/phase1/proposals/apply_prerequisite_refinements.py`): validator PASS,
no cycles, lesson prerequisite links 66 -> 75, 58 lessons / 61 outcomes / 8 projects unchanged.

## The 18 affected lessons (plus one recommendation)

| # | Lesson | Existing prerequisites | Proposed prerequisites | Educational justification | Project impact (lessons required before a project) |
|---|---|---|---|---|---|
| 1 | M00-L04 Probability | M00-L03 Vectors & matrices | M00-L02 Algebra & functions | probability needs fractions and functions, not matrices | none |
| 2 | M00-L05 Slopes & derivatives | M00-L04 Probability | M00-L02 Algebra & functions | slopes build on functions and graphs, not probability | none |
| 3 | M02-L01 NumPy | M01-L06 Functions, M00-L03 | **M01-L08 Modules**, M00-L03 | `import numpy` needs modules; stops M01-L07/L08 being skippable | M01-L07 and M01-L08 become required for every project from PRJ-M02 on |
| 4 | M02-L02 DataFrames | M02-L01 | M02-L01, **M01-L07 Files & errors** | loading data means reading files and handling errors | as row 3 |
| 5 | M03-L04 Scaling & features | M03-L03 Seaborn | **M03-L01 Descriptive stats, M02-L03 Missing values** | scaling uses mean/std of clean data; plotting is not needed | none (PRJ-M03 now requires all of M03 directly) |
| 6 | M03-L07 Storytelling with charts | M03-L06 Pipelines | **M03-L03 Seaborn** | storytelling needs plots, not ML pipelines | none |
| 7 | M04-L06 KNN & SVM | M04-L05 Decision trees | **M04-L04 Logistic regression, M03-L04 Scaling** | needs the classification idea and feature scaling, not trees | M04-L06 leaves the required path of PRJ-M05 and PRJ-M07 (still required for PRJ-M04) |
| 8 | M04-L07 Classification metrics | M04-L06 | **M04-L04** | metrics need one classifier; owner may also move this lesson earlier (Audit B F-07) | none |
| 9 | M05-L02 Random forests | M05-L01 | M05-L01, **M04-L05 Decision trees** | a forest is many trees; makes the dependency explicit | none |
| 10 | M05-L05 K-means | M05-L04 Tuning & imbalance | **M03-L04 Scaling, M00-L03 Vectors** | clustering needs distances and scaling, not tuning | M05-L05 leaves the required path of PRJ-M07 (still required for PRJ-M05) |
| 11 | M05-L06 PCA | M05-L05 K-means | **M00-L03, M03-L04** | PCA needs vectors and scaling, not clustering | none |
| 12 | M06-L03 Vector databases | M06-L02 Prompting, M05B-L03 | **M06-L01 Foundation models**, M05B-L03 | similarity search does not need prompting | none |
| 13 | M06-L05 Agents | M06-L04 RAG | **M06-L02 Prompting** | agents need prompting and tools; RAG is optional | none (PRJ-M06 now requires all of M06 directly) |
| 14 | M06-L06 Evaluation & safety | M06-L05 Agents | **M06-L02** | evaluation and safety apply to any LLM use | none |
| 15 | M06-L07 Running models locally | M06-L06 | **M06-L01** | the plan's fallback if free APIs vanish must be reachable early | none |
| 16 | M07-L01 Capstone scoping | M05-L06 PCA | **M05-L04 Tuning, M05-L06**; recommended **CX-L01 Git** | model selection uses tuning; version the capstone from day one | none |
| 17 | CX-L03 Interview prep | M05-L01 | M05-L01, **M02-L06 SQL** | SQL is commonly assessed; stops SQL being a dead end | none |
| 18 | CX-L04 Open source | CX-L01 Git | CX-L01, **M01-L08 Reading others' code** | contributing starts with reading code | none |
| P | All 8 projects | last lesson of the module | **every lesson of the module** | a module project integrates the whole module | keeps project readiness intact (see next table) |

## Project readiness before and after (lessons that must be completed first, transitively)

| Project | Tier | Before | After | Leaves the required path | Joins the required path |
|---|---|---|---|---|---|
| PRJ-M01 Expense tracker | guided | 8 | 8 | -- | -- |
| PRJ-M02 Dataset cleaning | guided | 15 | 17 | -- | M01-L07, M01-L08 |
| PRJ-M03 EDA report | guided | 21 | 23 | -- | M01-L07, M01-L08 |
| PRJ-M04 Regression/loan model | portfolio | 28 | 28 | M03-L02, M03-L03 (plotting) | M01-L07, M01-L08 |
| PRJ-M05 Customer segmentation | portfolio | 34 | 33 | M03-L02, M03-L03, M04-L06 | M01-L07, M01-L08 |
| PRJ-M05B Digit classifier | portfolio | 28 | 28 | M03-L02, M03-L03 | M01-L07, M01-L08 |
| PRJ-M06 RAG chatbot | portfolio | 35 | 35 | M03-L02, M03-L03 | M01-L07, M01-L08 |
| PRJ-M07 Capstone | portfolio | 40 | 38 | M03-L02, M03-L03, M04-L06, M05-L05 | M01-L07, M01-L08 |

## Questions for the owner before approval
1. **Plotting (M03-L02/L03) leaves the required path of the portfolio projects.** Their rubric scores communication,
   so I recommend adding `M03-L07 Storytelling with charts` as a prerequisite of PRJ-M04..PRJ-M07 (that brings plotting
   back in). Approve, or accept plotting as optional?
2. Is it acceptable that KNN/SVM (M04-L06) and K-means (M05-L05) are no longer required before the capstone? (They
   remain in the recommended path and their own module projects.)
3. 10 lessons become prerequisites of no other lesson (e.g. M03-L07, M06-L05). They stay in the recommended path and
   in their module project. Acceptable?

To apply after approval: run the script with `--apply`, review `git diff curriculum/manifest.yaml`, run
`make test && make validate`, and record the decision.
