# Authoring work order (Educational Content Engineer + Python/Notebook Engineer)

Obey docs/agents/COMMON-RULES.md. Follow .claude/skills/lesson-writer/SKILL.md, with these orchestrator overrides:
- **Do not edit curriculum/manifest.yaml** (the orchestrator records status and authoring evidence).
- **Gold standard:** the reviewed pilot `content/m01-python-fundamentals/m01-l01-variables-and-data-types/` (lesson.md,
  notebook.ipynb, quiz.yaml, exercises.yaml, name-tags.svg) and its review reports
  `docs/agent-reports/M01-L01-educational-review.md` (16 defects a first draft had -- avoid them) and
  `M01-L01-educational-review-2.md`. Match its structure and quality.

For each assigned lesson (its approved `brief.md` is the specification; follow it closely):
1. `lesson.md` (templates/lesson.md): front matter equal to the manifest/brief (id, module, objectives verbatim,
   duration_minutes, difficulty, prerequisites, outcomes, context_example, resources = the brief's verified
   resources_to_verify in the same order, notebook, gpu, licences). Sections in order: intro + Colab link
   (`https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/<lesson path>/notebook.ipynb`),
   `## How to follow this lesson` (three access levels, D-034: read only / in-browser runner -- say "available for
   lessons that use only standard Python" if the notebook is stdlib-only, otherwise "this lesson needs libraries, so use
   option 3" / Colab or local Jupyter), Learning goals, Why it matters, Intuition first (with a small SVG diagram:
   `<title>`, `<desc>`, greyscale-safe, plus a text equivalent), Worked example (`###` steps), Exercises (`###` Warm-up /
   Practice / Challenge; explain what a failed check looks like), Common mistakes (3-5 `###`), Self-check quiz (all 5
   questions as `- **A.**` list options with `<details>` answers, identical to quiz.yaml), Go deeper (2-3 links with the
   exact catalogue URLs and honest descriptions; NC/ND sources link-only), optional Video omitted.
2. `notebook.ipynb` from templates/notebook.ipynb: metadata kb.lesson_id, Colab badge to this exact path, cleared
   outputs, seeds fixed, exercises tagged `kb:starter:<id>` / `kb:check:<id>` (ids warm-up-1, practice-1[, practice-2],
   challenge-1), starters use `...` and never crash, checks are `assert` with teaching hints in a sensible order then
   `print("Correct!")`, plus "use the variables; do not type the answer" where relevant. Quiz at the end with
   `<details>` answers. Optional/networked cells guarded by `RUN_OPTIONAL = False`.
3. `quiz.yaml` (5 questions; every objective assessed; predict-output answers are executed by the validator).
4. `exercises.yaml` (reference solutions; every objective practised by at least one exercise).
5. Accuracy: run every code block; paste only real outputs. Define every new term in plain words. Intuition before
   formulas. No concept used before it is taught (check prerequisites and the module order).

Verify each lesson before moving on (all must PASS):
```
PYTHONPATH=tools .venv/bin/python -m kb validate-lessons <ID>
PYTHONPATH=tools .venv/bin/python -m kb validate-notebooks <path>/notebook.ipynb --execute
PYTHONPATH=tools .venv/bin/python -m kb test-exercises <ID>
```
(`validate-curriculum` may report status errors because the manifest still says brief_approved -- ignore those.)

Report: `docs/agent-reports/<WORK-ORDER>-authoring.md` with, per lesson: files, minutes per section (total within
45-90 and close to duration_minutes), deviations from the brief and why, the three command results, known weaknesses.

## Lessons learned from reviews (MANDATORY -- the same defects recurred in M00, M01 and the pilot)
1. **Never print an exercise's answer anywhere in the lesson** (worked example, tables, common mistakes, quiz). Worked
   examples use DIFFERENT data/values from the exercises. Grep your lesson.md for each solution's key expression.
2. **Hints teach, never hand over the answer.** The last hint may name the tool or concept, not the finished line.
3. **The challenge must be harder than the practice** and its check must be able to fail for plausible wrong answers
   (try at least 5 wrong answers against each check and record them in your report).
4. **Exercise instructions must work for both paths:** the website's in-browser runner (one code box per exercise with
   "Run", "Check my answer", "Stop"; messages "Correct!" / "Not yet. Hint: ...") for stdlib-only lessons, and notebooks
   (Shift+Enter, check cell, `AssertionError: Not yet. Hint: ...`). Library lessons: notebook/Colab only -- say so.
5. Every question the lesson asks the learner must be answered or checked somewhere.
6. Statements like "same level goes left to right" must be exactly true; note exceptions briefly.
7. No statistic, price, date or model output without a verified source; otherwise label it "illustrative".
