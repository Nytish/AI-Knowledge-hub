---
lesson_id: M01-L06
title: Functions
module: M01
brief_status: approved
outcomes: [OUT-M01-04]
objectives:
  - "You will be able to define a function with def, parameters and return, and call it with positional and keyword arguments."
  - "You will be able to explain the difference between returning and printing a value, and predict which variables a function can see (local versus global scope)."
  - "You will be able to give a parameter a default value, write a one-line docstring, and test a function with a few assert statements."
prerequisites: [M01-L05]
recommended: []
duration_minutes: 80
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "Unit conversion: one km_to_miles function reused for many distances instead of repeating the formula."
  alternatives:
    - region: india
      description: "Adding a tax rate to a price, with the rate as a parameter (example rates such as 5, 12 or 18 percent; an illustration, not tax advice)."
    - region: global
      description: "Splitting a restaurant bill among friends with an optional tip percentage that has a default value."
datasets: []
resources_to_verify: [RES-PYDOCS-TUTORIAL-CONTROLFLOW, RES-PY4E-BOOK-CH04]
misconceptions:
  - "Printing inside a function is the same as returning; a function that only prints returns None, so its result cannot be used in a calculation."
  - "Defining a function runs it; the body runs only when the function is called with parentheses."
  - "Variables created inside a function are available outside it; they are local and disappear after the call."
  - "Writing the function name without parentheses (km_to_miles instead of km_to_miles(5)) calls it."
  - "A return inside a loop just skips one step; it ends the whole function immediately."
exercise_plan:
  warm-up: "Objective 1: define km_to_miles(km) that returns km * 0.621371. Check: results for 0, 1 and 42.195 within a tolerance, and the return value is a float."
  practice: "Objective 2: the starter's price_with_tax prints the result instead of returning it. Fix it so price_with_tax(100, 18) returns 118.0. Check: the returned value equals 118.0 and is not None."
  challenge: "Objective 3: define split_bill(total, people, tip_percent=10) with a docstring, returning each person's share rounded to 2 decimals; then add two assert tests of your own. Check: split_bill(1000, 4) == 275.0, split_bill(1000, 4, tip_percent=0) == 250.0, split_bill.__doc__ is not None."
quiz_focus:
  - "Predict the output of def f(): print(3) followed by x = f(); print(x) (predict-output, executed by the validator; print vs return) -- objective 2"
  - "After def g(): y = 5 and calling g(), what does print(y) give? (single-choice; NameError, scope) -- objective 2"
  - "Which call uses a keyword argument? (single-choice) -- objective 1"
  - "When does the body of a function run? (single-choice; defining vs calling) -- objective 1"
  - "Given def area(w, h=2), what is area(3)? (single-choice; default parameters) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "The 'function as a machine' diagram (inputs, body, return value) has a full text description."
  - "Call traces are printed (entering, returning) so the order of execution can be followed as text."
  - "No information is carried by colour alone; code is always text."
  - "New terms (function, define, call, parameter, argument, return value, scope, default, docstring, assert) are defined on first use."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M01-L06 Functions

## Summary
Learners package reusable logic in functions, understand return versus print and local scope, and test their functions with asserts. Functions are how the rest of the course organises every data-cleaning step and model helper.

## Learner profile and prerequisites
- Needs M01-L05 (conditions and loops used inside function bodies) and earlier collections.
- Must not assume exceptions (M01-L07) or modules / imports (M01-L08). `*args`, `**kwargs`, lambdas and recursion are out of scope.

## Learning objectives
1. Define and call functions; positional and keyword arguments. Evidence: warm-up; quiz q3, q4.
2. Return versus print; local scope. Evidence: practice; quiz q1, q2.
3. Defaults, docstrings, assert tests. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** km-to-miles conversion.
- **Alternatives:** tax added to a price (India, example rates only); bill splitting with a default tip (global).

## Teaching sequence
1. Hook (3 min): the same formula copied three times, then changed in only two places. 2. `def`, parameters, `return`, calling (15 min).
3. Return versus print; None (10 min). 4. Scope: local versus global, with a printed trace (10 min).
5. Keyword arguments and defaults; docstrings (10 min). 6. Testing with `assert`, linking to the course's check cells (7 min). 7. Exercises and quiz (25 min).

## Common misconceptions
See the front matter; "Common mistakes" covers print versus return, define versus call, scope and missing parentheses.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). The challenge's own asserts are not graded for content, only that the check values pass.

## Quiz plan
Five items as in `quiz_focus` (2 + 2 + 1). The predict-output item is executed by the validator.

## Notebook plan
Standard library only, no data files. Cells: definition demos, return-versus-print demo, scope trace, defaults and docstrings, three exercise pairs, quiz, summary. Seconds to run; fits the in-browser runner. The mutable-default-argument pitfall is mentioned in a "going further" note only.

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-PYDOCS-TUTORIAL-CONTROLFLOW -- Python tutorial ch. 4, sections "Defining Functions" and "More on Defining Functions" | link | PSF-2.0 expected (unverified for this page) |
| RES-PY4E-BOOK-CH04 -- *Python for Everybody* ch. 4 "Functions" | link only | CC BY-NC-SA 3.0 per book source (D-042) |
No external datasets.

## Accessibility and low-bandwidth
See the front matter. One small SVG; no video.

## Risks and open questions
1. Py4E ch. 4 introduces `import random` and `math` before M01-L08; acceptable as reading, flagged for the drafter.
2. The tax example uses rates as illustrative parameters; the lesson must not present them as current legal rates.

## Owner approval
Pending.
