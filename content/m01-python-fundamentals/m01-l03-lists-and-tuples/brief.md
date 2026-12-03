---
lesson_id: M01-L03
title: Lists and tuples
module: M01
brief_status: approved
outcomes: [OUT-M01-02]
objectives:
  - "You will be able to create a list, read and slice its items by position, and change it with item assignment, append, insert and remove."
  - "You will be able to answer questions about a list of numbers with len, sum, min, max, sorted and the in operator."
  - "You will be able to explain the difference between a mutable list and an immutable tuple, unpack a tuple into variables, and predict what happens after b = a compared with b = a.copy()."
prerequisites: [M01-L02]
recommended: []
duration_minutes: 80
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "A week of daily step counts from a fitness tracker (synthetic): one list of seven whole numbers to update, summarise and sort."
  alternatives:
    - region: india
      description: "Monthly rainfall in millimetres for a city during the monsoon months (synthetic values, clearly labelled as invented)."
    - region: global
      description: "A location as a (latitude, longitude) tuple: a pair of values that belong together and should not change by accident."
datasets: []
resources_to_verify: [RES-PYDOCS-TUTORIAL-DATASTRUCTURES, RES-PY4E-BOOK-CH08, RES-PY4E-BOOK-CH10]
misconceptions:
  - "b = a makes a copy; both names refer to the same list, so changing b also changes a (the name-tag model from M01-L01)."
  - "steps.sort() returns the sorted list; it sorts in place and returns None, while sorted(steps) returns a new list."
  - "x = my_list.append(5) stores the new list; append returns None."
  - "The last item is at index len(list); it is at len(list) - 1 (or -1), and len(list) gives an IndexError."
  - "Tuples are just lists with round brackets; they cannot be changed, which is why they suit fixed records such as coordinates."
exercise_plan:
  warm-up: "Objective 1: in the given steps list, change Wednesday's value to 8500 and append Sunday's count 4000. Check: steps equals the expected seven-item list."
  practice: "Objective 2: set average_steps, best_day_steps and has_10k (whether 10000 is in the list) using built-ins on steps, not typed numbers. Check: values match the expected numbers and has_10k is a bool."
  challenge: "Objective 3: the starter makes backup = steps and then changes steps. Make backup a real copy so it keeps the original values, and unpack location into lat and lon. Check: backup equals the original list, backup is not steps, and (lat, lon) == location."
quiz_focus:
  - "Predict the output of a = [1, 2]; b = a; b.append(3); print(a) (predict-output, executed by the validator; aliasing) -- objective 3"
  - "What does print([3, 1, 2].sort()) show? (single-choice; sort returns None) -- objective 2"
  - "Which index gives the last item of a 7-item list? (single-choice; off-by-one) -- objective 1"
  - "Result of [10, 20, 30, 40][1:3] (single-choice; slicing reused from M01-L02) -- objective 1"
  - "Which is the better type for a fixed (latitude, longitude) pair and why? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "The aliasing diagram (two name tags on one list) has a full text description and is repeated as printed output showing both names change."
  - "Lists are printed in full rather than described only in charts; no chart is needed."
  - "No information is carried by colour alone; code is always text."
  - "New terms (list, item, index, mutable, immutable, tuple, unpacking, alias, copy) are defined on first use."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M01-L03 Lists and tuples

## Summary
Learners store many values in one list, change and summarise it with built-in functions, and use tuples for fixed records. The aliasing idea (two names, one list) completes the name-tag model from M01-L01 and prevents a classic bug in data work.

## Learner profile and prerequisites
- Needs M01-L02 (indexing and slicing transfer directly to lists) and M01-L01 (name-tag model).
- Must not assume loops (M01-L05) or `def` (M01-L06); all summaries use built-ins (`len`, `sum`, `min`, `max`, `sorted`, `in`). List comprehensions are not used.

## Learning objectives
1. Create, read, slice and modify lists. Evidence: warm-up; quiz q3, q4.
2. Summarise with built-ins. Evidence: practice; quiz q2.
3. Lists versus tuples; unpacking; aliasing and copying. Evidence: challenge; quiz q1, q5.

## Context examples
- **Primary (global):** a week of step counts (synthetic).
- **Alternatives:** monsoon rainfall (India, synthetic); a coordinate tuple (global).

## Teaching sequence
1. Hook (3 min): seven separate variables versus one list. 2. Creating lists, indexing and slicing (reuse M01-L02) (12 min).
3. Changing lists: assignment, `append`, `insert`, `remove`; methods return None (12 min). 4. Built-ins and `in` (10 min).
5. Tuples, immutability, unpacking (10 min). 6. Aliasing versus copying with the name-tag diagram (10 min). 7. Exercises and quiz (23 min).

## Common misconceptions
See the front matter; "Common mistakes" covers aliasing, `sort()` versus `sorted()`, `x = list.append(...)` and the last index.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). Checks use exact list equality and `is not` for the copy.

## Quiz plan
Five items as in `quiz_focus` (2 for objective 1, 1 for objective 2, 2 for objective 3). Predict-output items are executed by the validator.

## Notebook plan
Standard library only; all numbers synthetic and written in the notebook. Cells: demos for each section, aliasing demo with printed output, three exercise pairs, quiz, summary. Seconds to run; fits the in-browser runner.

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-PYDOCS-TUTORIAL-DATASTRUCTURES -- Python tutorial ch. 5 "Data Structures" (lists, tuples) | link | PSF-2.0 expected (unverified for this page) |
| RES-PY4E-BOOK-CH08 -- *Python for Everybody* ch. 8 "Lists" | link only | CC BY-NC-SA 3.0 per book source (D-042) |
| RES-PY4E-BOOK-CH10 -- *Python for Everybody* ch. 10 "Tuples" | link only | CC BY-NC-SA 3.0 per book source (D-042) |
No external datasets.

## Accessibility and low-bandwidth
See the front matter. One small SVG; no video.

## Risks and open questions
1. Both Py4E chapters use loops and dictionaries before this course teaches them; the lesson names the sections to read now.
2. `extend` and nested lists are mentioned only briefly. Confirm scope.

## Owner approval
Pending.
