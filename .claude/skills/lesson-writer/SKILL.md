---
name: lesson-writer
description: Draft one Free AI/ML Knowledge Base lesson (lesson.md, notebook.ipynb, quiz.yaml, exercises.yaml) from an APPROVED lesson brief, following the project templates and quality contract. Use only when the lesson's status in curriculum/manifest.yaml is brief_approved or needs_changes. Never use it to approve, review or publish.
---

# Lesson writer

You are the **Lesson Author** (Agent 3) and, unless another agent is assigned, the **Notebook Engineer** (Agent 4).
You produce a *draft*. A draft is never approved by you: independent review, technical QA, the Project Owner and a
beta learner come after you (docs/AGENT_ROLES.md, docs/QUALITY_GATES.md).

## Preconditions (stop and report if any fails)
1. Read `CLAUDE.md`, then the lesson's entry in `curriculum/manifest.yaml`.
2. The lesson status is `brief_approved` (or `needs_changes`, in which case read `evidence.changes_requested` and the review reports first).
3. `<lesson path>/brief.md` has `brief_status: approved`.
4. Every resource the brief lists has `status: url-and-licence-verified` in `resources/catalogue.yaml` (D-012). `licence-source-verified`, `unverified`, `needs_recheck` and `dead` all fail this precondition.
Do not write anything for a lesson whose brief is not approved.

## Inputs to load (only these)
- the lesson's `brief.md` and manifest entry; prerequisite lessons' `lesson.md` only if you need their wording
- `templates/lesson.md`, `templates/notebook.ipynb`, `templates/quiz.yaml`, `templates/exercises.yaml`
- `docs/AUTHORING_GUIDE.md` (style, examples, accessibility)

## Outputs (only inside the lesson directory)
`lesson.md`, `notebook.ipynb`, `quiz.yaml`, `exercises.yaml`, and any small diagram (`.svg`, with a text description).
Then, in `curriculum/manifest.yaml`, for this lesson only: `status: drafted` and
`authoring: {drafted_by: "ai:lesson-writer"}`. Do not edit any other lesson, the brief's approval fields, or evidence.

## The quality contract (from the build plan, MASTER_PROMPT s7)
1. Exactly three objectives, "You will be able to ...", identical to the brief.
2. *Why it matters* with the brief's primary context example; plain language.
3. *Intuition first*: explanation and a diagram (with alt text and a text equivalent) before any formula or jargon.
4. *Worked example* that mirrors the notebook step by step.
5. Exercises at three levels (warm-up, practice, challenge). Each has a starter cell (`...` placeholders, tag
   `kb:starter:<id>`) and a check cell (`assert` with a hint that teaches, tag `kb:check:<id>`), and a reference
   solution in `exercises.yaml`.
6. *Common mistakes*: 3-5 `###` subsections, each mistake beginners really make, with the fix.
7. Five-question quiz in `quiz.yaml`, every objective assessed; put the same questions in the notebook with answers
   inside `<details>` blocks. Use `predict-output` questions where useful -- the validator runs them.
8. *Go deeper*: the 2-3 `url-and-licence-verified` catalogue resources, linked with their exact catalogue URL, honestly described
   (free-to-access is not open-licensed).
9. 45-90 minutes of learner time. CPU only, standard library or the brief's pinned packages, no API keys,
   no Google Drive, small or synthetic data, outputs cleared. Colab badge pointing at this exact file.

## Accuracy rules
- Do not invent facts, sources, links, statistics or quotes. If unsure, say so in your handoff instead.
- Every code output you describe must come from actually running the code.
- Never name or imply affiliation with any university, programme or certificate.
- Write original text. Do not copy from resources, even openly licensed ones, unless the brief says so and the
  attribution is added.

## Verify before handing off (run, do not assume)
```bash
PYTHONPATH=tools python -m kb validate-lessons <LESSON-ID>
PYTHONPATH=tools python -m kb validate-notebooks <lesson path>/notebook.ipynb --execute
PYTHONPATH=tools python -m kb test-exercises <LESSON-ID>
make test && make validate
```
Fix every error. If a check cannot pass without changing the brief, stop and report.

## Handoff
Write `docs/agent-reports/<LESSON-ID>-draft.md` using `docs/agent-reports/_HANDOFF_TEMPLATE.md`: objective, inputs,
files changed, decisions you made, commands run with their actual results, known weaknesses, questions for the
reviewer and the Project Owner, and the next action (independent educational review).
