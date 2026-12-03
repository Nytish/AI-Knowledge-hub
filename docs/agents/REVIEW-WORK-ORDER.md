# Review work orders (independent; reviewers never edit lesson files)

Obey docs/agents/COMMON-RULES.md. READ-ONLY on lessons, briefs and the manifest; write only your report.
For each lesson record the reviewed hash: `PYTHONPATH=tools .venv/bin/python -m kb hash-lesson <ID>`.

## Educational review (Agent 5) -- report docs/agent-reports/<BATCH>-educational-review.md
Use templates/review-educational.md per lesson (15 items, OK/Minor/Major, with locations). Be as demanding as the pilot
reviews (docs/agent-reports/M01-L01-educational-review.md). For absolute beginners worldwide (second-language readers,
phones): technical correctness of every statement (RUN every code block and quoted output; quote mismatches);
objectives measurable and each practised + assessed; concepts never used before taught (check prerequisites and module
order); cognitive load vs duration; intuition before jargon; misconceptions real; exercises clear and fair, hints teach,
answers not given away elsewhere in the lesson; quiz answers/explanations correct; plain inclusive language;
accessibility (alt text + text equivalent for diagrams, heading order, no colour-only meaning); access levels stated
honestly; resources described accurately (NC/ND link-only, no copied text); no institution names; no invented facts
(statistics, prices, model outputs must be sourced or clearly labelled illustrative). Per lesson: result pass (no Major)
or changes_requested, then a numbered "Required changes" list with exact text fixes where possible.

## Technical QA (Agent 8) -- report docs/agent-reports/<BATCH>-technical-qa.md
Per lesson: `kb validate-lessons`, `kb validate-notebooks <nb> --execute` (record runtime), `kb test-exercises`,
`kb scan-secrets <dir>`; cross-check every quoted output in lesson.md and notebook markdown against execution; quiz
answers verified; lesson.md quiz == quiz.yaml; Colab badge path; cleared outputs; no network or downloads in executed
cells; RUN_OPTIONAL guards; runtime < 120 s; stdlib-only lessons also run their exercises in Pyodide
(`prototypes/browser-runner/vendor/pyodide/pyodide.mjs`, Node) -- starter fails, solution passes; dataset licences per
D-057. Per lesson: pass/fail with problems.

## Revision (author role, different agent from reviewers) -- report docs/agent-reports/<BATCH>-revision.md
Apply every Required change and every QA problem; map each item -> change; re-run the three gate commands per lesson.

## Confirmation (independent) -- report docs/agent-reports/<BATCH>-confirmation.md
Verify each Required change/QA problem is resolved on the new hash, re-run the gate, look for regressions; pass/fail.
