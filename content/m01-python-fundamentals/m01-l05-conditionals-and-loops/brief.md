---
lesson_id: M01-L05
title: Conditionals and loops
module: M01
brief_status: approved
outcomes: [OUT-M01-03]
objectives:
  - "You will be able to write if / elif / else statements with comparison operators and and / or / not to choose between actions, ordering the conditions correctly."
  - "You will be able to write for loops over lists, strings, range() and dict.items() that build up a result such as a count, a total or a new list."
  - "You will be able to write a while loop with a stopping condition that is guaranteed to become false, use break where it helps, and explain how an infinite loop happens."
prerequisites: [M01-L04]
recommended: []
duration_minutes: 85
difficulty: beginner
context_examples:
  primary:
    region: india
    description: "A slab-based electricity bill (synthetic rates, not a real tariff): the first 100 units at one price, units above that at a higher price."
  alternatives:
    - region: global
      description: "Turning exam scores into grade bands (A, B, C, fail) and counting how many students passed."
    - region: global
      description: "Saving a fixed amount every month until a savings target is reached, counting the months with a while loop."
datasets: []
resources_to_verify: [RES-PYDOCS-TUTORIAL-CONTROLFLOW, RES-PY4E-BOOK-CH03, RES-PY4E-BOOK-CH05]
misconceptions:
  - "Using = instead of == in a condition (a SyntaxError in an if statement)."
  - "Ordering elif conditions loosely: checking score >= 50 before score >= 90 means the A branch is never reached, because the first true branch wins."
  - "Expecting range(1, 5) to include 5; the end is excluded, as in slicing."
  - "Resetting the accumulator inside the loop (total = 0 inside the for), so only the last value counts."
  - "A while loop whose condition never changes runs forever; something in the body must move it towards false."
  - "Indentation is decoration; it defines which lines belong to the if or the loop."
exercise_plan:
  warm-up: "Objective 1: with units = 250 and the slab rule (first 100 units at 3 per unit, the rest at 5) compute bill with if / else, using the variables. Check: bill == 1050 (the hint explains 100 * 3 + 150 * 5)."
  practice: "Objective 2: loop over the given scores list to compute passed (count of scores >= 50) and passed_scores (a new list of those scores). Check: exact count and list."
  challenge: "Objective 3: starting from balance = 0 and saving 1500 per month, use a while loop to find months until balance >= 10000. Check: months == 7 and balance == 10500; the runner's time limit stops an accidental infinite loop."
quiz_focus:
  - "Which grade does score = 95 get when the elif chain checks >= 50 first? (single-choice; branch-order misconception) -- objective 1"
  - "Predict the output of print(list(range(1, 5))) (predict-output, executed by the validator) -- objective 2"
  - "A loop prints only the last total; what is wrong? (single-choice; accumulator reset) -- objective 2"
  - "Which while loop stops? (single-choice among three short loops) -- objective 3"
  - "Value of not (3 > 2 and 1 > 2) (single-choice; boolean operators) -- objective 1"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "Each flowchart (if / elif / else, for, while) has a full text description written as numbered steps."
  - "Loop traces are shown as printed tables (iteration, value, running total) so the steps can be followed without a diagram."
  - "Indentation is explained in words and code uses 4 spaces consistently; screen-reader users are told how to hear indentation levels."
  - "No information is carried by colour alone; code is always text."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M01-L05 Conditionals and loops

## Summary
Learners make programs decide (if / elif / else) and repeat (for, while). Together with the collections from M01-L03 and M01-L04, this is enough to process real records one by one, which every later data lesson relies on.

## Learner profile and prerequisites
- Needs M01-L04 (dictionaries, sets) and earlier lessons (bool from M01-L01, lists from M01-L03).
- Must not assume `def` (M01-L06), files or exceptions (M01-L07). List comprehensions are shown only as a one-line preview, not required.

## Learning objectives
1. Conditions and branch order. Evidence: warm-up; quiz q1, q5.
2. for loops with accumulators. Evidence: practice; quiz q2, q3.
3. while loops that stop. Evidence: challenge; quiz q4.

## Context examples
- **Primary (India):** slab electricity bill (synthetic rates).
- **Alternatives (global):** grade bands; savings target.

## Teaching sequence
1. Hook (3 min): "how much is my bill?" depends on a condition. 2. Comparisons, `and` / `or` / `not`, `if` / `elif` / `else`, indentation (15 min).
3. for loops over lists, strings, `range()` and `dict.items()`; the accumulator pattern; tracing tables (20 min).
4. while loops, stopping conditions, `break`, `continue`; infinite loops and how to stop them (12 min). 5. Exercises and quiz (35 min).

## Common misconceptions
See the front matter; "Common mistakes" covers `=` versus `==`, branch order, `range` end, accumulator reset and infinite loops.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). Because functions come in M01-L06, the warm-up check tests one value of `units`; after M01-L06 the same logic can be wrapped in a function and tested with several values.

## Quiz plan
Five items as in `quiz_focus` (2 + 2 + 1). The predict-output item is executed by the validator.

## Notebook plan
Standard library only; synthetic data written in the notebook. Cells: condition demos, loop traces printed as tables, a while demo with a safe bound, three exercise pairs, quiz, summary. Seconds to run; the in-browser runner stops runaway loops after its time limit.

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-PYDOCS-TUTORIAL-CONTROLFLOW -- Python tutorial ch. 4 "More Control Flow Tools" (if, for, range, break) | link | PSF-2.0 expected (unverified for this page) |
| RES-PY4E-BOOK-CH03 -- *Python for Everybody* ch. 3 "Conditional execution" | link only | CC BY-NC-SA 3.0 per book source (D-042) |
| RES-PY4E-BOOK-CH05 -- *Python for Everybody* ch. 5 "Iteration" | link only | CC BY-NC-SA 3.0 per book source (D-042) |
No external datasets.

## Accessibility and low-bandwidth
See the front matter. Small SVG flowcharts with text descriptions; no video.

## Risks and open questions
1. Py4E ch. 3 includes try / except, which is taught in M01-L07; the lesson points readers to the relevant sections.
2. 85 minutes is near the upper limit; `continue` could move to a "going further" box if timing runs over.

## Owner approval
Pending.
