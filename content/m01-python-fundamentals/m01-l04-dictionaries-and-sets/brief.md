---
lesson_id: M01-L04
title: Dictionaries and sets
module: M01
brief_status: approved
outcomes: [OUT-M01-02]
objectives:
  - "You will be able to create a dictionary, look up, add and update values by key, and use .get() with a default to avoid a KeyError."
  - "You will be able to inspect a dictionary with keys(), values(), items(), len and the in operator, and combine these with sum, max and sorted."
  - "You will be able to remove duplicates with a set, compute union, intersection and difference, and choose between a list, tuple, dictionary and set for a given task."
prerequisites: [M01-L03]
recommended: []
duration_minutes: 75
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "A small shop's stock count: item name as key, quantity in stock as value (synthetic), updated after a delivery and a sale."
  alternatives:
    - region: india
      description: "Languages spoken by students in two classes (for example Hindi, Tamil, Bengali, English; synthetic lists): sets show all languages, the shared ones and those only in one class."
    - region: global
      description: "A phone book mapping names to numbers (made-up), used to show fast look-up by key instead of searching a list."
datasets: []
resources_to_verify: [RES-PYDOCS-TUTORIAL-DATASTRUCTURES, RES-PY4E-BOOK-CH09]
misconceptions:
  - "Dictionaries are indexed by position, so stock[0] gives the first item; they are indexed by key."
  - "Looking up a missing key returns None; stock['tea'] raises a KeyError, while stock.get('tea', 0) returns the default."
  - "{} creates an empty set; it creates an empty dictionary, and set() creates an empty set."
  - "Sets keep order and can be indexed; they are unordered collections without positions."
  - "Any value can be a key; keys must be immutable, so a list cannot be a key (a tuple can)."
  - "A dictionary can hold the same key twice; assigning to an existing key replaces its value."
exercise_plan:
  warm-up: "Objective 1: in the stock dictionary set rice to 25 and add sugar with 10. Check: stock equals the expected dictionary."
  practice: "Objective 2: set total_items to the sum of all quantities, has_tea to whether 'tea' is a key, and tea_count with .get() and default 0. Check: expected values, has_tea is a bool, and no KeyError."
  challenge: "Objective 3: from two lists of languages (with duplicates) compute all_languages, shared and only_class_a as sets, and set best_type = ... to the name of the best container for a phone book ('dict'). Check: set equality and best_type == 'dict'."
quiz_focus:
  - "Predict the output of d = {'a': 1}; d['a'] = 5; print(d) (predict-output, executed by the validator; duplicate-key misconception) -- objective 1"
  - "What happens with stock['tea'] when 'tea' is not a key? (single-choice; KeyError vs get) -- objective 1"
  - "Result of len({'x': 1, 'y': 2}.items()) (single-choice) -- objective 2"
  - "type({}) is ... (single-choice; empty dict vs empty set) -- objective 3"
  - "Best container for 'unique visitors' (single-choice: list, tuple, dict, set) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "The key-value diagram is also shown as a printed two-column text table (key, value)."
  - "The Venn diagram for union, intersection and difference has a full text description and the results are printed as sets."
  - "No information is carried by colour alone in the Venn diagram; regions are labelled with text."
  - "New terms (dictionary, key, value, look-up, set, union, intersection, difference) are defined on first use."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M01-L04 Dictionaries and sets

## Summary
Learners use dictionaries for labelled data and sets for unique values and comparisons, then choose the right container for a job. Dictionaries become records and JSON-like data later; sets are the quickest way to find unique or shared values.

## Learner profile and prerequisites
- Needs M01-L03 (lists, tuples, `in`, built-ins, mutability).
- Must not assume loops (M01-L05) or `def` (M01-L06); no looping over `items()` yet (it is shown as printed output only). Dictionary comprehensions are not used.

## Learning objectives
1. Create, read, update dictionaries; `.get()`. Evidence: warm-up; quiz q1, q2.
2. Inspect dictionaries with views and built-ins. Evidence: practice; quiz q3.
3. Sets and choosing a container. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (global):** shop stock (synthetic).
- **Alternatives:** classroom languages (India, synthetic); phone book (global, made-up).

## Teaching sequence
1. Hook (3 min): finding an item's quantity in two parallel lists is clumsy. 2. Dictionaries: create, look up, add, update, `KeyError`, `.get()` (15 min).
3. `keys()`, `values()`, `items()`, `in`, `len`, `sum` (10 min). 4. Sets: duplicates removed, `set()` versus `{}`, union, intersection, difference (15 min).
5. Choosing a container: a short comparison table (7 min). 6. Exercises and quiz (25 min).

## Common misconceptions
See the front matter; "Common mistakes" covers positional indexing, `KeyError`, `{}` and unordered sets.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). Checks use dictionary and set equality (order-independent).

## Quiz plan
Five items as in `quiz_focus` (2 + 1 + 2). The predict-output item is executed by the validator.

## Notebook plan
Standard library only; all data synthetic and written in the notebook. Cells: dictionary demos, views, set demos, container table, three exercise pairs, quiz, summary. Printed sets are sorted with `sorted()` for display so outputs are stable. Seconds to run; fits the in-browser runner.

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-PYDOCS-TUTORIAL-DATASTRUCTURES -- Python tutorial ch. 5, sections "Sets" and "Dictionaries" | link | PSF-2.0 expected (unverified for this page) |
| RES-PY4E-BOOK-CH09 -- *Python for Everybody* ch. 9 "Dictionaries" | link only | CC BY-NC-SA 3.0 per book source (D-042) |
No external datasets.

## Accessibility and low-bandwidth
See the front matter. One small SVG Venn diagram with text description; no video.

## Risks and open questions
1. Py4E ch. 9 is built around counting words with loops and files; the lesson points to the first sections only.
2. The objective-2 summary uses only built-ins; looping over `items()` is taught in M01-L05. Confirm.

## Owner approval
Pending.
