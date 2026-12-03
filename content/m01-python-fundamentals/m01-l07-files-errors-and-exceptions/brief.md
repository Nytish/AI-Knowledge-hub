---
lesson_id: M01-L07
title: Files, errors and exceptions
module: M01
brief_status: approved
outcomes: [OUT-M01-05, OUT-M01-06]
objectives:
  - "You will be able to write and read a text file with open() inside a with block, choosing the mode 'w', 'a' or 'r', and process its lines one by one with strip()."
  - "You will be able to read a traceback from the bottom up to find the exception type, the message and the line that failed, and name the exception raised by common mistakes (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError, FileNotFoundError)."
  - "You will be able to handle an expected error with try / except (plus else and finally where useful) around the smallest possible block, and raise a ValueError with a clear message for invalid input."
prerequisites: [M01-L06]
recommended: []
duration_minutes: 85
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "A temperature sensor's log file (synthetic, written by the notebook): one reading per line, with one corrupted line that must be skipped and counted."
  alternatives:
    - region: india
      description: "A small shop's daily sales log in rupees (synthetic), where one day is recorded as 'closed' instead of a number."
    - region: global
      description: "A program that expects a settings file which does not exist yet, handled with FileNotFoundError and a friendly message."
datasets:
  - name: "Synthetic sensor log"
    source: "Written by the notebook itself with fixed values (about 10 lines, one deliberately invalid); no download"
    license_status: synthetic-original
resources_to_verify: [RES-PYDOCS-TUTORIAL-ERRORS, RES-PYDOCS-TUTORIAL-INPUTOUTPUT, RES-PY4E-BOOK-CH07]
misconceptions:
  - "Opening with 'w' adds to the file; it erases the old content first, and 'a' appends."
  - "Lines read from a file have no newline; each line ends with '\\n' unless strip() is used, so float('21.5\\n') is fine but comparisons with '21.5' fail."
  - "Reading a traceback from the top; the most useful information (exception type and message) is in the last line."
  - "A bare except: is a safe default; it hides real bugs such as typos (NameError), so catch the specific exception."
  - "Wrapping a whole program in one big try block; keep try around only the line that can fail."
  - "Forgetting to close files; a with block closes the file automatically, even after an error."
exercise_plan:
  warm-up: "Objective 1: write the three given readings to readings.txt (one per line) with a with block, then read the file back into line_count and first_line (stripped). Check: line_count == 3 and first_line == the first reading as text."
  practice: "Objective 2: three short broken snippets are shown as comments with their tracebacks; set error_names = [...] to the exception type of each, in order. Check: error_names == ['ValueError', 'KeyError', 'ZeroDivisionError']."
  challenge: "Objective 3: write parse_readings(lines) that converts each line to float, skips lines that raise ValueError and counts them, returning (values, bad_count); raise ValueError('no lines to parse') for an empty list. Check: results on the synthetic log, and that an empty list raises ValueError."
quiz_focus:
  - "Which line of a traceback names the exception type? (single-choice; read bottom-up) -- objective 2"
  - "Predict the output of int('3.5') inside try / except ValueError that prints 'bad' (predict-output, executed by the validator) -- objective 3"
  - "What does mode 'w' do to an existing file? (single-choice; overwrite misconception) -- objective 1"
  - "Exception raised by {'a': 1}['b'] (single-choice) -- objective 2"
  - "Why is except: without a type risky? (single-choice; bare except hides bugs) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 10
accessibility:
  - "Tracebacks are shown as text (never screenshots), with the important last line explained in words."
  - "The try / except / else / finally flow diagram has a full text description written as numbered steps."
  - "File contents are printed with repr() where newlines matter, so the invisible '\\n' is visible and readable by screen readers."
  - "No information is carried by colour alone (tracebacks are not explained by their red colour)."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M01-L07 Files, errors and exceptions

## Summary
Learners save and load text files, read error messages calmly, and handle expected problems with try / except instead of letting a program crash. Real data is messy; skipping and counting bad lines is the first data-cleaning skill used in M02.

## Learner profile and prerequisites
- Needs M01-L06 (functions; the challenge is a function) and M01-L05 (loops over lines).
- Must not assume modules (M01-L08), CSV or JSON libraries; files are plain text. `with` and context managers are taught only as "the safe way to open files".

## Learning objectives
1. Write and read text files. Evidence: warm-up; quiz q3.
2. Read tracebacks; name common exceptions. Evidence: practice; quiz q1, q4.
3. Handle and raise exceptions. Evidence: challenge; quiz q2, q5.

## Context examples
- **Primary (global):** sensor log with a corrupted line (synthetic).
- **Alternatives:** shop sales log with "closed" (India, synthetic); missing settings file (global).

## Teaching sequence
1. Hook (3 min): a program that crashes on line 7 of 10. 2. Writing and reading files with `with open(...)`, modes, `strip()` (20 min).
3. Anatomy of a traceback; six common exceptions, each triggered safely in a commented or guarded cell (15 min).
4. `try` / `except` / `else` / `finally`; catch specific exceptions; keep the try small (12 min). 5. `raise ValueError(...)` for bad input (5 min). 6. Exercises and quiz (30 min).

## Common misconceptions
See the front matter; "Common mistakes" covers `'w'` overwriting, newline characters, reading tracebacks top-down, bare `except:` and huge try blocks.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). Broken snippets are shown as comments so the notebook runs top to bottom.

## Quiz plan
Five items as in `quiz_focus` (1 + 2 + 2). The predict-output item is executed by the validator.

## Notebook plan
Standard library only. The notebook writes its own small files in the working directory with fixed names and mode `'w'`, so re-runs give the same result; a final pre-written cell removes them. Cells: file demos, guarded exception demos, three exercise pairs, quiz, summary. Under 10 s. In-browser runner: Pyodide provides an in-memory file system, so `open()` should work there; this is unverified and must be tested by technical QA.

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-PYDOCS-TUTORIAL-ERRORS -- Python tutorial ch. 8 "Errors and Exceptions" | link | PSF-2.0 expected (unverified for this page) |
| RES-PYDOCS-TUTORIAL-INPUTOUTPUT -- Python tutorial ch. 7 "Input and Output" (reading and writing files) | link | PSF-2.0 expected (unverified for this page) |
| RES-PY4E-BOOK-CH07 -- *Python for Everybody* ch. 7 "Files" | link only | CC BY-NC-SA 3.0 per book source (D-042) |
Dataset: synthetic sensor log written by the notebook (synthetic-original).

## Accessibility and low-bandwidth
See the front matter. No video; one small SVG.

## Risks and open questions
1. Two outcomes in one lesson at 85 minutes; if timing runs over, `else` / `finally` move to "going further".
2. The cleanup cell needs `import os` before M01-L08 teaches imports; it is pre-written and labelled as a preview. Alternative: leave the small files in place. Owner/drafter to decide.
3. File writing in the in-browser runner is unverified (see notebook plan).

## Owner approval
Pending.
