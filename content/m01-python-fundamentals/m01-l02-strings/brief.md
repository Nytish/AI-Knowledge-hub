---
lesson_id: M01-L02
title: Strings
module: M01
brief_status: approved
outcomes: [OUT-M01-01]
objectives:
  - "You will be able to get single characters and parts of a string with positive and negative indexing and slicing, and find its length with len()."
  - "You will be able to clean and inspect text with string methods (strip, lower, upper, replace, startswith, find, count) and explain why a method returns a new string instead of changing the original."
  - "You will be able to build formatted text with f-strings, including inserting variables and showing a number with a fixed number of decimal places."
prerequisites: [M01-L01]
recommended: []
duration_minutes: 75
difficulty: beginner
context_examples:
  primary:
    region: india
    description: "A vehicle registration number such as 'MH12AB1234' (made-up): slicing gives the state code 'MH', the district number '12' and the last four digits."
  alternatives:
    - region: global
      description: "Cleaning a city name typed into a web form with extra spaces and random capitals ('  pUNE ') before comparing it with a list of cities."
    - region: global
      description: "Printing a tidy receipt line such as 'Total: Rs 748.50 for 3 items' from numbers computed earlier."
datasets: []
resources_to_verify: [RES-PYDOCS-TUTORIAL-INTRO, RES-PY4E-BOOK-CH06]
misconceptions:
  - "The first character is at index 1; Python counts from 0, and the last character is at len(s) - 1 or -1."
  - "A slice s[a:b] includes position b; the end is excluded."
  - "Calling name.upper() changes name; strings are immutable, so the result must be assigned (name = name.upper())."
  - "'Delhi' == 'delhi' is True; comparison is case-sensitive, so normalise with lower() first."
  - "Forgetting the f before the quotes, so '{total}' is printed literally."
exercise_plan:
  warm-up: "Objective 1: from plate = 'MH12AB1234' set state_code, district and last_four using indexing and slicing (use the variable; do not type the characters). Check: values 'MH', '12', '1234' and the starter's plate is unchanged."
  practice: "Objective 2: from raw_city = '  pUNE ' produce clean_city in lower case with no surrounding spaces. Check: clean_city == 'pune' and raw_city still equals '  pUNE '."
  challenge: "Objective 3: from total = 748.5 and count = 3 build receipt exactly 'Total: Rs 748.50 for 3 items' with one f-string. Check: exact string equality, and total and count keep their types."
quiz_focus:
  - "Predict the output of print('Python'[1:4]) (predict-output, executed by the validator; end-excluded misconception) -- objective 1"
  - "What is 'chai'[-1]? (single-choice; negative indexing) -- objective 1"
  - "After s = 'hi'; s.upper(), what is s? (single-choice; immutability misconception) -- objective 2"
  - "Value of 'Delhi' == 'delhi' (true/false; case sensitivity) -- objective 2"
  - "Which line prints 'Price: 3.50' from price = 3.5? (single-choice; f-string and :.2f) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "The index diagram (characters with positive and negative positions) is also given as a printed two-row text table."
  - "Strings with leading or trailing spaces are shown with visible markers (for example printed with repr()), because spaces are invisible on screen and to screen readers."
  - "No information is carried by colour alone; code is always text, never a screenshot."
  - "Plain, short sentences; new terms (index, slice, method, immutable, f-string) are defined on first use."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M01-L02 Strings

## Summary
Learners work with text: pick out parts with indexing and slicing, clean it with methods and produce tidy output with f-strings. Text cleaning and formatting appear in almost every data task, and f-strings were deliberately deferred here from M01-L01.

## Learner profile and prerequisites
- Needs M01-L01 (variables, `type()`, `str()`, `int()`, `float()`).
- Must not assume lists (M01-L03), loops (M01-L05) or functions (M01-L06). `split()` returns a list, so it is mentioned only as a preview and not used in exercises.

## Learning objectives
1. Indexing, slicing, `len()`. Evidence: warm-up; quiz q1, q2.
2. String methods and immutability. Evidence: practice; quiz q3, q4.
3. f-strings with formatting. Evidence: challenge; quiz q5.

## Context examples
- **Primary (India):** a made-up vehicle registration number.
- **Alternatives (global):** a messy form entry; a receipt line.

## Teaching sequence
1. Hook (3 min): "which state is this vehicle from?" 2. Strings as sequences; index diagram; negative indices; `len()` (12 min).
3. Slicing with start, end (excluded) and omitted parts (10 min). 4. Methods, method-call syntax, immutability (15 min).
5. f-strings and `:.2f` (10 min). 6. Common mistakes, exercises and quiz (25 min).

## Common misconceptions
See the front matter; "Common mistakes" covers counting from 1, the excluded slice end, immutability and the missing `f`.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). Each task says "use the variables; do not type the answer text". Checks also confirm the original string is unchanged.

## Quiz plan
Five items as in `quiz_focus` (2 + 2 + 1). The predict-output item is executed by the validator.

## Notebook plan
Standard library only, no data files. Cells: index table, slicing demos, method demos with `repr()`, f-string demos, three exercise pairs, quiz, summary. Seconds to run; fits the in-browser runner (D-053).

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-PYDOCS-TUTORIAL-INTRO -- Python tutorial, section "Text" | link | PSF-2.0 (catalogue, verified) |
| RES-PY4E-BOOK-CH06 -- *Python for Everybody* ch. 6 "Strings" | link only | CC BY-NC-SA 3.0 per book source (D-042) |
No datasets; the registration number and values are made up.

## Accessibility and low-bandwidth
See the front matter. No video; one small SVG index diagram with text equivalent.

## Risks and open questions
1. Py4E ch. 6 uses loops over strings and `split()`, which this lesson has not taught; the lesson should say which sections to read now.
2. The currency is written "Rs" rather than the rupee sign to keep typing easy on all keyboards. Confirm.

## Owner approval
Pending.
