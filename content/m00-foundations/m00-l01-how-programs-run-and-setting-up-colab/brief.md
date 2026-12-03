---
lesson_id: M00-L01
title: How programs run and three ways to run code
module: M00
brief_status: approved
outcomes: [OUT-M00-01]
objectives:
  - "You will be able to explain in plain words what happens when a program runs: instructions are carried out one at a time, top to bottom, and each produces output, a stored result or an error."
  - "You will be able to choose one of the three ways to follow a lesson (read only, the in-browser Python runner, or Google Colab / local Jupyter) and run a code cell, read its output and start again from the top."
  - "You will be able to complete an auto-checked exercise by replacing ... with an arithmetic expression, running the check cell, and using the error type and hint to correct a wrong answer."
prerequisites: []
recommended: []
duration_minutes: 60
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "A cooking recipe: a program is a list of precise steps carried out in order; swapping two steps (bake before mixing) changes the result."
  alternatives:
    - region: india
      description: "Making chai step by step (boil water, add tea leaves, add milk and sugar, strain), used to show that order matters and that a missing step produces an 'error'."
    - region: global
      description: "A pocket calculator compared with Python: typing 7 * 24 into a code cell gives the hours in a week, just as a calculator would, but the cell can be saved and re-run."
datasets: []
resources_to_verify: [RES-PY4E-BOOK-CH01, RES-JUPYTER-TRY]
misconceptions:
  - "The computer understands what I mean; in fact it follows exactly what is written, so a missing bracket stops the whole cell with a SyntaxError."
  - "Notebook cells can be run in any order without consequences; running a later cell first gives a NameError or stale results, so 'restart and run all' is the safe reset."
  - "An error message means I broke the computer; errors are normal, harmless messages whose last line names the problem."
  - "You need a Google account or an installation to learn; every lesson can be read without either, and the exercises run in the browser without an account."
  - "A cell shows every value it computes; a notebook cell only displays the last expression automatically, so print() is needed to show earlier ones."
exercise_plan:
  warm-up: "Objective 2 and 3: choose an access level, run the starter, then replace answer = ... with an expression for the hours in a week. Check: answer == 168."
  practice: "Objective 1: the starter cell (already written) prints 2 + 3, then 2 * 3, then 2 ** 3. Predict the last printed value before running and set last_value = ... to it. Check: last_value == 8."
  challenge: "Objective 3: a group of 4 buys tickets at 120 each plus a booking fee of 15 per person; write ONE expression with brackets for the total. Check: total == 540; the hint explains operator order if the learner gets 480 + 15 = 495."
quiz_focus:
  - "Order: two cells run bottom first -- what happens? (single-choice; probes run-in-any-order misconception) -- objective 1"
  - "Predict the output of a cell that prints 1 + 1 and then 3 * 3 (predict-output, executed by the validator) -- objective 1"
  - "Which access level needs no account and no installation but still runs code? (single-choice) -- objective 2"
  - "Reading an error: which line of a traceback names the problem? (single-choice, shows a short SyntaxError) -- objective 3"
  - "True/false: after an AssertionError in a check cell you must restart the whole notebook (false: fix the answer and re-run the two cells) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: true
  estimated_runtime_seconds: 5
accessibility:
  - "The three access levels are shown as a numbered text list and a small table (needs account? needs install? runs code?), not as an image only."
  - "The 'program runs top to bottom' diagram has a full text description; the same order is shown by printed output in the notebook."
  - "Instructions for clicking Run name both the button label and the keyboard shortcut (Shift+Enter), so mouse-free users can follow."
  - "Screenshots of Colab, if any, have alt text and are optional; every step is also written as text."
  - "The page states honestly that the in-browser runner downloads several MB on first use, so learners on slow or metered connections can choose read-only mode."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M00-L01 How programs run and setting up Colab

## Summary
The very first lesson: what a program is, how a computer runs it step by step, and how to follow every later lesson. It teaches the three access levels (D-034) instead of "set up Colab" only, and the exercise format (replace `...`, run the check) used everywhere afterwards.

## Learner profile and prerequisites
- Complete beginner; no programming, no terminal, no account assumed.
- No prerequisites. Must not assume variables, types or strings (M01-L01); the `answer = ...` pattern is introduced only as "the check looks for this name", with a forward link to M01-L01.

## Learning objectives
1. Explain how a program runs (top to bottom). Evidence: practice; quiz q1, q2.
2. Choose an access level and run, read and restart a cell. Evidence: warm-up; quiz q3.
3. Use the exercise format and error messages to correct an answer. Evidence: warm-up, challenge; quiz q4, q5.

## Context examples
- **Primary (global):** a recipe as a program.
- **Alternatives:** making chai (India); a calculator versus a code cell (global).

## Teaching sequence
1. Hook (3 min): a recipe with two steps swapped. 2. What a program is: instructions, order, output, errors (10 min).
3. The three access levels (10 min): (1) read only, no account, no install; (2) in-browser runner, no account, standard library only, first use downloads the runtime; (3) Google Colab (free Google account) or local Jupyter (Python installed).
4. Running a cell, reading output, last-expression display versus `print()`, restart and run all (12 min).
5. Exercise format and reading an error calmly (10 min). 6. Exercises and quiz (15 min).

## Common misconceptions
See the front matter; the lesson's "Common mistakes" section covers the first four, and the fifth is shown in step 4.

## Exercise plan
Warm-up (objectives 2, 3), practice (objective 1), challenge (objective 3), as in the front matter. Only arithmetic (`+ - * / **` and brackets) and `print()` are used. Every check fails on the `...` starter and passes on the reference answer (`kb test-exercises`).

## Quiz plan
Five items as in `quiz_focus`: two for objective 1, one for objective 2, two for objective 3. The predict-output item is executed by the validator. Answers in `<details>`.

## Notebook plan
Standard library only, no data files, runs in seconds. Cells: Colab primer (markdown, also explaining levels 1 and 2), run-a-cell demo, last-expression demo, a deliberate SyntaxError shown as a comment (so the notebook still runs top to bottom), three exercise pairs, quiz, summary. All exercises fit the in-browser runner (D-053).

## Resources and licences
| Resource | Use | Licence (expected, unverified) |
|---|---|---|
| RES-PY4E-BOOK-CH01 -- *Python for Everybody* ch. 1 "Why should you learn to write programs?" | link only | CC BY-NC-SA 3.0 per book source (as ch. 2, D-042) |
| RES-JUPYTER-TRY -- jupyter.org "Try Jupyter" (in-browser JupyterLite) | link, optional | site terms not checked; tool, link only |
| RES-GOOGLE-COLAB -- Google Colab (catalogue, unverified) | link, level 3 | terms not observed; link only |
No datasets.

## Accessibility and low-bandwidth
See the front matter. No video; one small SVG diagram with text description.

## Risks and open questions
1. Title says "setting up Colab"; the content teaches three access levels. Should the manifest title change (orchestrator decision)?
2. RES-JUPYTER-TRY needs no account but is a third-party service; confirm it is acceptable as an extra no-account option or drop it.
3. Introducing `answer = ...` before M01-L01 explains variables: keep it as a "fill the gap" convention only.

## Owner approval
Pending.
