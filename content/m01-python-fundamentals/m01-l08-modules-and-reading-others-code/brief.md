---
lesson_id: M01-L08
title: Modules and reading others' code
module: M01
brief_status: approved
outcomes: [OUT-M01-07, OUT-M01-08]
objectives:
  - "You will be able to import standard-library modules with import, from ... import and as, and find out what a module offers with help() and dir()."
  - "You will be able to put functions in your own .py module, import them into a notebook, and explain what the if __name__ == '__main__': guard does."
  - "You will be able to read a short unfamiliar program systematically (find its inputs, outputs and function calls, read docstrings, trace it with print), predict its output and fix a small bug in it."
prerequisites: [M01-L07]
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "Summarising simulated dice-game scores with the statistics and random modules (seeded) instead of writing mean and median by hand."
  alternatives:
    - region: india
      description: "A teammate's function that computes a train journey's duration from 'HH:MM' departure and arrival times, with a bug for journeys that cross midnight."
    - region: global
      description: "Counting the days until a project deadline with the datetime module."
datasets: []
resources_to_verify: [RES-PYDOCS-TUTORIAL-MODULES, RES-PYDOCS-TUTORIAL-STDLIB]
misconceptions:
  - "Naming your own file random.py or statistics.py; it hides the standard-library module of the same name."
  - "Standard-library modules must be installed with pip; they come with Python (pip is for third-party packages)."
  - "from module import * is a convenient default; it fills the namespace and hides where names come from."
  - "Importing a module only makes its names available; the module's top-level code also runs once on import."
  - "After editing a module file, re-running import picks up the change; in a running notebook the old version stays loaded until restart (or importlib.reload)."
  - "Reading someone else's code from the first line to the last; it is faster to start from where it is called and follow the data."
exercise_plan:
  warm-up: "Objective 1: using the statistics module (imported in any of the three styles), set mean_score and median_score for the given scores list. Check: values equal the expected numbers."
  practice: "Objective 2: the starter cell writes fare_tools.py from a text block (file writing from M01-L07); complete the fare function inside that text, run the cell, then import fare_tools. Check: fare_tools.fare(12) equals the expected value and fare_tools.__name__ == 'fare_tools'."
  challenge: "Objective 3: a teammate's journey_minutes('22:30', '01:15') returns a negative number. Read it, set predicted = ... to what it returns now, then fix it. Check: predicted equals the buggy result, and the fixed function returns 165 for this case and correct values for two same-day journeys."
quiz_focus:
  - "Which import lets you write sqrt(16) without a prefix? (single-choice) -- objective 1"
  - "Do you need pip to use the statistics module? (true/false; stdlib misconception) -- objective 1"
  - "You saved a file called random.py next to your notebook; what happens to import random? (single-choice; shadowing) -- objective 2"
  - "When does the code under if __name__ == '__main__': run? (single-choice) -- objective 2"
  - "Predict the output of a short given function call (predict-output, executed by the validator; reading code by tracing) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 10
accessibility:
  - "The 'how import finds a module' diagram has a full text description written as an ordered list of places Python looks."
  - "The code-reading checklist is a numbered text list, usable with a screen reader and printable."
  - "Traces are printed as text tables (call, input, output), never as screenshots."
  - "No information is carried by colour alone; code is always text."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M01-L08 Modules and reading others' code

## Summary
Learners use the standard library instead of reinventing it, split their own code into modules, and practise a method for reading code they did not write. This closes M01 and prepares for M02, where nearly every line starts with an import, and for the M01 project.

## Learner profile and prerequisites
- Needs M01-L07 (writing a text file is used to create the module; tracebacks help with code reading) and M01-L06 (functions, docstrings).
- Must not assume pip, virtual environments, packages with `__init__.py` or third-party libraries; only standard-library modules are used (D-053).

## Learning objectives
1. Import styles; `help()` and `dir()`. Evidence: warm-up; quiz q1, q2.
2. Own modules and the `__main__` guard. Evidence: practice; quiz q3, q4.
3. Reading, predicting and fixing others' code. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** dice-game scores with `statistics` and seeded `random`.
- **Alternatives:** a teammate's train-duration bug (India); deadline countdown with `datetime` (global).

## Teaching sequence
1. Hook (3 min): writing a median by hand versus `statistics.median`. 2. `import`, `from ... import`, `as`; `help()`, `dir()`; a short tour of `math`, `random`, `statistics`, `datetime` (15 min).
3. Own module: write a `.py` file, import it, top-level code runs on import, `__name__` and the guard, shadowing (15 min).
4. Reading others' code: a five-step checklist (entry point, inputs, outputs, docstrings, trace with print) (12 min). 5. Exercises and quiz (30 min).

## Common misconceptions
See the front matter; "Common mistakes" covers shadowing, pip for stdlib, `import *`, stale imports and top-to-bottom reading.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). The practice check calls `importlib.invalidate_caches()` (pre-written) so a fresh module is found on re-runs.

## Quiz plan
Five items as in `quiz_focus` (2 + 2 + 1). The predict-output item is executed by the validator.

## Notebook plan
Standard library only (`math`, `random` with a seed, `statistics`, `datetime`, `importlib`). The notebook writes `fare_tools.py` in the working directory and removes it at the end. Under 10 s. In-browser runner: writing and importing a module from Pyodide's in-memory file system is expected to work but is unverified; technical QA must test it.

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-PYDOCS-TUTORIAL-MODULES -- Python tutorial ch. 6 "Modules" | link | PSF-2.0 expected (unverified for this page) |
| RES-PYDOCS-TUTORIAL-STDLIB -- Python tutorial ch. 10 "Brief Tour of the Standard Library" | link | PSF-2.0 expected (unverified for this page) |
No datasets; scores are generated with a fixed seed.

## Accessibility and low-bandwidth
See the front matter. No video; one small SVG.

## Risks and open questions
1. Two outcomes in one lesson; the code-reading part could grow into the M01 project instead. Confirm the split.
2. Module import from the in-browser runner is unverified (see notebook plan).
3. `datetime` appears only in an alternative example; the challenge parses "HH:MM" with string methods so it does not depend on `datetime`.

## Owner approval
Pending.
