---
lesson_id: M01-L01
title: Variables and data types
module: M01
brief_status: approved
outcomes: [OUT-M01-01]
objectives:
  - "You will be able to create variables with clear names and explain that a variable is a name that refers to a value."
  - "You will be able to identify the type of a value (int, float, str, bool) with type() and predict the type of simple expressions."
  - "You will be able to convert values between types with int(), float() and str(), and fix the error caused by mixing text and numbers."
prerequisites: []
recommended: [M00-L01]
duration_minutes: 75
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "A weather station's daily reading: city name (text), temperature in degrees Celsius (decimal number), number of rainy days this month (whole number) and whether it is raining now (true/false)."
  alternatives:
    - region: india
      description: "A cricket scorecard: batter name (text), runs (whole number), strike rate (decimal number) and whether the batter is out (true/false)."
    - region: global
      description: "A shopping receipt: item name, price per item and quantity, where the price arrives as text from a form and must be converted before calculating the total."
datasets: []
resources_to_verify: [RES-PYDOCS-TUTORIAL-INTRO, RES-PY4E-BOOK-CH02]
misconceptions:
  - "Reading = as 'is equal to' (maths) instead of 'now refers to' (assignment), so x = x + 1 looks impossible."
  - "Treating \"5\" and 5 as the same thing: \"5\" + \"3\" gives \"53\", and \"5\" + 3 raises a TypeError."
  - "Expecting int(3.9) to round to 4; it truncates to 3. And int(\"3.9\") raises a ValueError."
  - "Expecting 7 / 2 to be 3 (it is 3.5, a float); // is floor division, and its result is an int only when both values are ints."
  - "Invalid or confusing names: starting with a digit, spaces, case differences (Total vs total), reusing built-in names such as str or type."
exercise_plan:
  warm-up: "Create city (str), temperature (float), rainy_days (int) and is_raining (bool) with given values. Check: values and types exactly as specified."
  practice: "A price and a quantity arrive as text (\"249.50\" and \"3\"). Convert them and compute total_cost as a float. Check: total_cost == 748.5 and isinstance(total_cost, float)."
  challenge: "The starter shows (as a comment) a scorecard line that would crash with TypeError when joining text and a number, plus summary = ... to complete. Write a working version so that summary == \"Runs: 45\" exactly. Check: exact string equality, and runs is still an int."
quiz_focus:
  - "Type of 7 / 2 (single-choice; probes integer-division misconception) -- objective 2"
  - "Predict the output of print(type(\"42\")) (predict-output, executed by the validator) -- objective 2"
  - "True/false: int(3.9) gives 4 (truncation vs rounding) -- objective 3"
  - "a = 5; b = a; a = 6 -- what is b? (predict-output; the name-tag model) -- objective 1"
  - "Result of \"5\" + \"3\" (single-choice; text vs number) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: true
  estimated_runtime_seconds: 10
accessibility:
  - "The 'name points to a value' diagram has a full text description, and the same idea is shown as a printed table in the notebook."
  - "No information is carried by colour alone; code is always text, never a screenshot."
  - "Reading works on a phone; the brief says honestly that typing the exercises is easier on a laptop, and the notebook can be read without running it."
  - "The in-browser Python runner is keyboard-operable (labelled code box, Run and Stop buttons, output announced via aria-live) and works at 320px width (prototype test, docs/phase1/C3-browser-runner-investigation.md)."
  - "Plain, short sentences for non-native English readers; each new term (variable, value, type, convert) is defined on first use."
approval:
  approved_by: "project-owner (delegated decision D-038, D-043)"
  approved_on: "2026-11-20"
---

# Brief: M01-L01 Variables and data types

*Pilot lesson for the content engine (decision D-002). Drafted by the orchestrator for the Project Owner's approval; no lesson text or notebook exists yet.*

## Summary
After this lesson a complete beginner can store information in named variables, recognise the four basic types of value (whole numbers, decimal numbers, text and true/false), and convert between them. It is the first Python lesson because every later lesson stores and transforms values. It is also the pilot for the whole production pipeline, so it is deliberately small and fully auto-checkable.

## Learner profile and prerequisites
- Assumes no programming experience and no maths beyond arithmetic.
- No required prerequisite lessons. M00-L01 (how programs run, setting up Colab) is *recommended*; because it may not exist yet, this lesson carries its own short Colab primer (decision D-011).
- Must not assume: knowledge of the terminal, installing software, English programming jargon, or a Google account. Access follows the owner's three-level policy (D-034): (1) the whole lesson can be read and learned with no account and no installation; (2) the exercises can be run in the browser with no account (Pyodide runner, target capability); (3) optionally in Google Colab (Google account) or local Python.

## Learning objectives
1. Create clearly named variables and explain "a variable is a name that refers to a value". Evidence: warm-up exercise (exact names required); quiz q4 (name-tag reassignment).
2. Identify and predict types with `type()`. Evidence: worked example; quiz q1 and q2.
3. Convert with `int()`, `float()`, `str()` and fix the text-plus-number error. Evidence: practice and challenge exercises; quiz q3 and q5.

## Context examples
- **Primary (global):** a weather station's daily reading. Temperature, place names and rain are understood everywhere.
- **Alternative (India):** a cricket scorecard, kept from the source plan's India-context examples (D-010).
- **Alternative (global):** a shopping receipt where prices arrive as text, which motivates type conversion.
The author uses the weather example throughout and the other two in exercises, so the lesson does not switch context too often.

## Teaching sequence
1. **Access primer (5 min):** three ways to follow along, stated honestly (D-034): read only (no account, no install); run the exercises in the in-browser Python runner (no account; first use downloads the Python runtime, several MB); or open the full notebook in Google Colab (free Google account) or local Jupyter (Python installed). Then: what a code cell is, how to run it, what the output area shows, how to start again.
2. **Hook (3 min):** a weather reading written as plain text; how do we let the computer remember each part?
3. **Intuition (10 min):** a variable is a *name tag attached to a value* (not a box). Diagram plus text description. Chosen because the box model misleads later, when lists are shared (M01-L03).
4. **Worked example (15 min):** create `city`, `temperature`, `rainy_days`, `is_raining`; print them; call `type()` on each; reassign `rainy_days = rainy_days + 1` and explain `=`.
5. **Types in expressions (7 min):** `7 / 2`, `7 // 2`, `2 * 3.0`, `"5" + "3"`; predict first, then run.
6. **Conversion (10 min):** `int()`, `float()`, `str()`, the TypeError from `"Runs: " + 45` and the ValueError from `int("3.9")`; read the error message calmly.
7. **Practice and quiz (10 min).**

## Common misconceptions
See the front matter. The lesson's "Common mistakes" section will cover the first four; naming rules are covered in the worked example and quiz q4.

## Exercise plan
- **Warm-up:** create three variables with exact values and types.
- **Practice:** convert text inputs and compute a total, with a float result.
- **Challenge:** the broken scorecard line is shown as a *comment* in the starter (so the notebook still runs top to bottom); the learner writes a working `summary = ...` that produces exactly `"Runs: 45"`.
Each exercise has a starter cell with `...` and a check cell with `assert` and a teaching hint. Naming rules (no leading digit, no spaces, case matters, avoid built-in names like `str`) are taught in the worked example and the "Common mistakes" section. `kb test-exercises M01-L01` must show that every check fails on the starter and passes on the reference solution.

## Quiz plan
Five questions: one for objective 1, two each for objectives 2 and 3, as listed in `quiz_focus`. `bool` is assessed in the warm-up (`is_raining`). The predict-output questions are executed by the validator so its answer is tested, not assumed. Answers sit in `<details>` blocks in the notebook.

## Notebook plan
- Standard library only; no installs, no data files, no API keys, no Google Drive.
- Runs in a few seconds on any CPU, in Google Colab, local Jupyter, or any Python 3.10+ environment.
- **Level 2 (no account):** each exercise (starter + check) also runs in the in-browser Python runner. The prototype (Pyodide 314.0.7, Python 3.14) executed all three planned exercises: every check failed on the `...` starter and passed on a solution; `"5" + 3` showed a readable TypeError; an endless loop was stopped after 5 s; no request left the site; no login, no server-side execution, no API key. Limitations shown to learners: runs only in the browser, first use downloads the Python runtime, standard library only, no `input()`, long-running code is stopped.
- **Level 3 (optional):** the full notebook in Google Colab or local Jupyter. CI (Python 3.12) remains the authority that the notebook runs; nothing in this lesson depends on 3.12-vs-3.14 differences.
- Cells: Colab primer (markdown), setup, worked example, three exercise pairs (starter + check), quiz in `<details>`, summary.
- Outputs cleared in the committed file; CI executes it.

## Resources and licences
| Resource | Access | Licence (catalogue) | Use |
|---|---|---|---|
| RES-PYDOCS-TUTORIAL-INTRO -- official Python tutorial, "An Informal Introduction to Python" | free, public documentation | PSF-2.0, verified from the CPython source licence file | link (adaptation allowed with attribution, not planned) |
| RES-PY4E-BOOK-CH02 -- *Python for Everybody*, chapter 2 (`https://www.py4e.com/html3/02-variables`) | free to access, no account to read | CC BY-NC-SA 3.0 per the book source (the site footer says CC BY 4.0; stricter licence recorded, D-042) | **link only** |
No datasets: all values are small, original and written in the notebook.
Verification status: both are `url-and-licence-verified` (2026-11-20): live pages opened in a headless Chromium browser without sign-in by an independent agent, plus licence evidence (docs/phase1/verification/C2-browser-check.md, screenshots). This is an automated check, not a human one (D-041).

## Accessibility and low-bandwidth
See the front matter. Additionally: the page has no video, and the diagram is a small SVG (target under 30 KB), so the lesson stays light on slow connections.

## Risks and open questions
1. **Third resource:** *Think Python* (3rd edition) is a strong fit, but its licence could not be verified, so it is not listed. Add it only after verification.
2. **f-strings:** the challenge uses `str()` and `+`; f-strings are deferred to M01-L02 (Strings) to keep one new idea at a time. Confirm.
3. **Python version:** CI uses Python 3.12; the notebook uses only features available in 3.10+, so a change in the Colab runtime version should not matter.
4. **Mental model:** "name tag" rather than "box". Recommended, but it differs from many beginner tutorials. Confirm.
5. **Timing:** the build plan's per-lesson estimate (review in about 2 hours) is measured on this pilot and used to re-estimate the schedule.
6. **No-account execution -- decided (D-034).** The browser runner meets the policy for this lesson (prototype evidence above). Conditions (D-039) now met in the prototype: the runtime loads only on the first Run (page open: 4.9 KB); first use downloads 6.35 MB gzip (measured; 13.55 MB raw); under throttling (1.6 Mbps, 150 ms, CPU x4) first Run to first output 35 s, later runs about 56 ms; MPL-2.0 text shipped; vendored files checksum-verified. Accepted as an opt-in exception to the 500 KB reading-page budget. Still untested: Firefox, Safari, a screen reader, a real phone.
7. **Resources -- resolved (D-041, D-042).** Both pages verified live; chapter-2 URL confirmed; py4e licence discrepancy handled by recording the stricter licence and linking only.

## Owner approval
**Approved 2026-11-20 as a delegated decision (D-038, D-043).** Answers to the open questions: (1) no third resource -- two verified resources meet the 2-3 rule; (2) f-strings deferred to M01-L02 -- yes; (3) Python version -- 3.10+ features only; (4) "name tag" model -- yes; (5) timings will be recorded during drafting and review; (6) and (7) resolved above. The mandatory human owner review of the drafted lesson remains with the Project Owner.

**Amendment 2026-11-20 (delegated, D-044), after the educational review:** the exercise plan gains a fourth exercise, `practice-2` (objective 2: predict and produce types, e.g. `7 // 2` gives an int and `7 / 2` a float); the challenge becomes a transfer task whose answer is not shown in the lesson (build exactly `"Runs: 45, strike rate: 112.5"` from a number and a text value); every task says "use the variables; do not type the numbers". Learner time revised from 60 to 75 minutes (author estimate 77, reviewer 70-80) and the quiz is reproduced in lesson.md for read-only learners (D-045). All other parts of the brief are unchanged.
