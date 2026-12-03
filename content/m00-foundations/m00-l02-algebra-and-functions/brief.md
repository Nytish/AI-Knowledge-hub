---
lesson_id: M00-L02
title: Algebra and functions
module: M00
brief_status: approved
outcomes: [OUT-M00-02]
objectives:
  - "You will be able to evaluate expressions using the order of operations and substitute given values into a formula, by hand and as a Python arithmetic expression."
  - "You will be able to describe a function as an input-to-output rule f(x), compute outputs from it, and read the slope m and intercept c of a straight line y = m*x + c from a table of values."
  - "You will be able to solve a one-step or two-step linear equation for an unknown and check the answer by substituting it back."
prerequisites: [M00-L01]
recommended: []
duration_minutes: 75
difficulty: beginner
context_examples:
  primary:
    region: india
    description: "An auto-rickshaw fare rule (synthetic numbers): fare = 50 + 15 * km, used as a formula, a function of distance and a straight line."
  alternatives:
    - region: global
      description: "Converting temperatures: F = 9/5 * C + 32, and solving it backwards to find C from a thermometer reading in F."
    - region: global
      description: "A phone plan with a fixed monthly charge plus a price per GB, compared with a second plan to see where the two lines cross."
datasets: []
resources_to_verify: [RES-PYDOCS-TUTORIAL-INTRO, RES-PYDOCS-OPERATOR-PRECEDENCE]
misconceptions:
  - "Working strictly left to right, so 2 + 3 * 4 is read as 20 instead of 14."
  - "Reading f(x) as 'f times x' rather than 'the output of rule f for input x'."
  - "Expecting -3 ** 2 to be 9 in Python; ** binds tighter than the minus sign, so it is -9 (write (-3) ** 2)."
  - "Using ^ for powers in Python; ^ is a different operator, ** is power."
  - "Assuming (a + b) squared equals a squared plus b squared."
  - "Moving a term across the equals sign without changing its sign, or dividing only one side."
exercise_plan:
  warm-up: "Objective 1: compute the fare for 12 km with the rule fare = 50 + 15 * km. Check: fare == 230."
  practice: "Objective 2: a table gives x = 0, 1, 2 and outputs 3, 5, 7. Set m = ... and c = ... for y = m*x + c. Check: m == 2 and c == 3."
  challenge: "Objective 3: a thermometer shows 98.6 F; rearrange F = 9/5 * C + 32 and write celsius = ... as an expression of 98.6. Check: abs(celsius - 37) < 1e-9; the hint shows how to check by substituting back."
quiz_focus:
  - "Value of 2 + 3 * 4 (single-choice; left-to-right misconception) -- objective 1"
  - "Predict the output of print(-3 ** 2) (predict-output, executed by the validator) -- objective 1"
  - "If f(x) = 2x + 1, what is f(4)? (single-choice; 'f times x' misconception) -- objective 2"
  - "Which line has the steeper slope, y = 3x + 1 or y = x + 10? (single-choice) -- objective 2"
  - "Solve 5x + 2 = 17 and pick the correct check by substitution (single-choice; sign-change misconception) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "Every formula is written in plain text and in Python syntax (2 * x, not 2x), so screen readers read it consistently."
  - "The straight-line graph has a text description and the same information as a printed table of x and y values."
  - "No information is carried by colour alone; the two phone-plan lines are distinguished by label and dash style."
  - "Short sentences; each maths term (expression, formula, function, slope, intercept, equation) is defined on first use."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M00-L02 Algebra and functions

## Summary
Learners refresh the algebra used throughout machine learning: order of operations, formulas, functions as rules, straight lines and solving simple equations. It comes right after M00-L01 because later maths lessons (vectors, probability, slopes) all build on formulas and functions.

## Learner profile and prerequisites
- Needs M00-L01 (running cells, the `answer = ...` exercise format). Arithmetic only; no algebra assumed beyond school basics.
- Must not assume Python variables, `def` functions (M01-L06) or loops. Python is used purely as a calculator; "function" here means the maths idea.

## Learning objectives
1. Order of operations and substitution. Evidence: warm-up; quiz q1, q2.
2. Functions as rules; slope and intercept. Evidence: practice; quiz q3, q4.
3. Solve and check linear equations. Evidence: challenge; quiz q5.

## Context examples
- **Primary (India):** auto-rickshaw fare rule (synthetic numbers, not a real tariff).
- **Alternatives (global):** temperature conversion; two phone plans whose lines cross.

## Teaching sequence
1. Hook (3 min): "how much for 12 km?" 2. Order of operations, `**`, brackets, the `-3 ** 2` trap (12 min).
3. Formulas and substitution (10 min). 4. Functions as input-output machines, f(x) notation, tables (12 min).
5. Straight lines: slope as "change in output per 1 step of input", intercept as the starting value (12 min).
6. Solving linear equations by undoing operations; check by substitution (10 min). 7. Exercises and quiz (16 min).

## Common misconceptions
See the front matter; the lesson's "Common mistakes" covers precedence, f(x) notation, `-3 ** 2` / `^`, and sign errors when rearranging.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). Answers are numbers or arithmetic expressions only; float answers are checked with a tolerance.

## Quiz plan
Five items as in `quiz_focus` (2 + 2 + 1 across the objectives). The `print(-3 ** 2)` item is executed by the validator.

## Notebook plan
Standard library only, no data. Cells: precedence demos, substitution demo, a pre-written table printed with `print()` (no plotting library in M00, D-053); three exercise pairs, quiz, summary. Runs in seconds; fits the in-browser runner.

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-PYDOCS-TUTORIAL-INTRO -- Python tutorial, "Using Python as a Calculator" | link | PSF-2.0 (catalogue, verified) |
| RES-PYDOCS-OPERATOR-PRECEDENCE -- Python reference, operator precedence table | link | PSF-2.0 expected (same docs licence; unverified for this page) |
No datasets; all numbers are synthetic and written in the notebook.

## Accessibility and low-bandwidth
See the front matter. The page has one small SVG graph (target under 30 KB) and no video.

## Risks and open questions
1. Neither resource teaches algebra itself; a free, openly licensed algebra text (for example an OpenStax book) would fit better, but its host was not reachable from this container. Owner to decide whether to look for one.
2. Lines are drawn as one static SVG, not plotted in the notebook (no matplotlib in M00). Confirm.

## Owner approval
Pending.
