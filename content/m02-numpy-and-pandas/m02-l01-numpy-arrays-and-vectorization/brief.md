---
lesson_id: M02-L01
title: NumPy arrays and vectorization
module: M02
brief_status: approved
outcomes: [OUT-M02-01]
objectives:
  - "You will be able to create NumPy arrays from lists and with np.arange, np.zeros and a seeded random generator, and report their shape, ndim and dtype."
  - "You will be able to select values from 1-D and 2-D arrays with indexing, slicing and boolean masks."
  - "You will be able to replace a Python loop with a vectorized expression (element-wise arithmetic, broadcasting and aggregation along an axis) and confirm that both give the same result."
prerequisites: [M01-L08, M00-L03]
recommended: []
duration_minutes: 80
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "Daily maximum temperatures for 5 cities over 14 days, stored as a 5 x 14 array: convert all of them from Celsius to Fahrenheit in one line, find each city's hottest day, and flag days above 35 degrees."
  alternatives:
    - region: india
      description: "Weekly onion prices (rupees per kg) in 4 wholesale markets (mandis) over 12 weeks: convert to rupees per quintal (x 100), compute each market's average, and find weeks where the price rose by more than 10 percent."
    - region: global
      description: "A shop's price list and quantities sold as two arrays: revenue per item is one multiplication, with no loop."
datasets:
  - name: "Synthetic city temperatures (5 cities x 14 days)"
    source: "Generated in the notebook: np.random.default_rng(42).normal(loc=city_means[:, None], scale=3, size=(5, 14)).round(1); city names and means written in the notebook"
    license_status: synthetic-original
  - name: "Synthetic mandi onion prices (4 markets x 12 weeks)"
    source: "Generated in the notebook: random walk from a starting price of 30 rupees/kg with np.random.default_rng(7); illustrative values, not real market data"
    license_status: synthetic-original
resources_to_verify: [RES-NUMPY-DOCS, RES-NUMPY-BROADCASTING, RES-NUMPY-INDEXING]
misconceptions:
  - "Expecting [1, 2, 3] * 2 on a list to double each value (it repeats the list); on an array it multiplies element-wise."
  - "Confusing shape (5, 14) with 'rows x columns' in the wrong order, or using axis=0 when they mean 'per city' (axis=1 here)."
  - "Using Python's and/or on arrays instead of & and |, and forgetting the brackets: (temps > 30) & (temps < 35)."
  - "Thinking a slice is a copy: changing a slice of an array changes the original (a view); .copy() is needed."
  - "Believing a seeded generator gives 'random' results that differ each run; with the same seed the numbers are identical, which is why exercises can be checked."
exercise_plan:
  warm-up: "Create prices = np.array of 6 given item prices and quantities = np.arange(1, 7); compute revenue = prices * quantities. Check: revenue.shape == (6,), np.allclose(revenue, expected) and revenue.dtype is a float dtype. (Objective 1)"
  practice: "From the seeded 5 x 14 temperature array, select city 2's last 7 days with a slice and build hot_days = a boolean mask of values above 35. Check: last_week.shape == (7,), hot_days.dtype == bool and hot_days.sum() equals the reference count computed from the same seed. (Objective 2)"
  challenge: "A starter function uses two nested loops to convert the mandi price array to rupees per quintal and compute each market's mean. Write a vectorized version (no loops) returning (per_quintal, market_means). Check: np.allclose against the loop version, market_means.shape == (4,), and the source of the function contains no 'for' (inspect.getsource). (Objective 3)"
quiz_focus:
  - "Shape of np.zeros((3, 4)).sum(axis=0) (single-choice; axis direction) -- objective 1 and 3"
  - "Predict the output of np.array([1, 2, 3]) * 2 versus [1, 2, 3] * 2 (predict-output, executed by the validator) -- objective 3"
  - "Which expression selects values between 30 and 35 (single-choice; & versus and, brackets) -- objective 2"
  - "a = np.arange(5); b = a[1:3]; b[0] = 99 -- what is a? (predict-output; views) -- objective 2"
  - "dtype of np.array([1, 2.5, 3]) (single-choice; upcasting to float64) -- objective 1"
notebook:
  cpu_only: true
  extra_packages: [numpy]
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
  - "The diagram of a 5 x 14 array with axis=0 and axis=1 arrows has a full text description and is repeated as a printed small array with row and column labels."
  - "No plots in this lesson; all results are printed as text or small tables."
  - "No information is carried by colour alone; code is always text, never a screenshot."
  - "The lesson is readable on a phone; running the notebook (Colab or local Python with NumPy) is easier on a laptop. NumPy lessons do not run in the in-browser stdlib runner (D-053)."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M02-L01 NumPy arrays and vectorization

## Summary
After this lesson a learner can store numbers in NumPy arrays, select parts of them, and compute on whole arrays at once instead of writing loops. It opens M02 because pandas (M02-L02 onwards) is built on NumPy arrays, and every later ML lesson uses vectorized code.

## Learner profile and prerequisites
- Arrives from M01 (Python fundamentals up to modules, M01-L08) and M00-L03 (vectors and matrices), so lists, loops, functions, `import` and the idea of a matrix with rows and columns are known.
- Must not assume: knowledge of NumPy, linear algebra beyond M00-L03, or performance concepts such as memory layout.
- Access: read-only on any device; run in Google Colab or local Python with NumPy (the browser runner is stdlib-only, D-053).

## Learning objectives
1. Create arrays and report shape/ndim/dtype. Evidence: warm-up; quiz q1 and q5.
2. Index, slice and mask arrays. Evidence: practice; quiz q3 and q4.
3. Vectorize a loop (element-wise maths, broadcasting, axis aggregation) and check equality with the loop. Evidence: challenge; quiz q1 and q2.

## Context examples
- **Primary (global):** temperatures for 5 cities over 14 days (used throughout the worked examples).
- **Alternative (India):** weekly onion prices in 4 mandis (challenge exercise); values are synthetic and illustrative.
- **Alternative (global):** a shop's prices times quantities (warm-up).

## Teaching sequence
1. **Hook (5 min):** convert 70 temperatures with a loop, then with one line; same answer, less code.
2. **Intuition (10 min):** an array is a grid of numbers of one type; shape is (rows, columns); diagram of axis=0 (down) and axis=1 (across).
3. **Worked example (25 min):** create arrays (`np.array`, `np.arange`, `np.zeros`, `np.random.default_rng(42)`), inspect shape/dtype, index and slice, boolean masks with `&` and `|`, views versus `.copy()`.
4. **Vectorization (15 min):** element-wise arithmetic, broadcasting a per-city offset (shape (5, 1)), `mean`/`max`/`argmax` with `axis`; `np.allclose` to compare with the loop.
5. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. The "Common mistakes" section covers list-versus-array `*`, axis direction, `and` versus `&`, and views; seeded randomness is explained in the worked example.

## Exercise plan
- **Warm-up (obj. 1):** build two arrays and multiply; check shape, values and dtype.
- **Practice (obj. 2):** slice one city's last week and build a boolean mask; check shape, dtype and count.
- **Challenge (obj. 3):** vectorize a nested-loop function; check equality with the loop result, output shape, and that no `for` remains.
Every check uses `assert` with a teaching hint; `kb test-exercises M02-L01` must show each fails on the starter and passes on the reference solution.

## Quiz plan
Five questions covering all objectives as listed in `quiz_focus` (obj. 1: q1, q5; obj. 2: q3, q4; obj. 3: q1, q2). Predict-output questions are executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy` only (preinstalled in Colab); no files, no downloads, no API keys.
- Data: two seeded synthetic arrays generated in the first code cell (generators described in `datasets`).
- Cells: setup and data, worked example, three exercise pairs (starter + check), quiz, summary. A timing comparison uses `time.perf_counter` on 100 000 values and prints the ratio only as an illustration (not asserted, because timings vary).
- Estimated runtime under 15 s on CPU; outputs cleared in the committed file.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-NUMPY-DOCS -- NumPy: the absolute basics for beginners | public documentation | BSD-3-Clause (catalogue: licence-source-verified; URL not yet browser-checked) | link |
| RES-NUMPY-BROADCASTING -- NumPy user guide: Broadcasting (proposed, resources/pending/WO-A2.yaml) | public documentation | BSD-3-Clause expected | link |
| RES-NUMPY-INDEXING -- NumPy user guide: Indexing on ndarrays (proposed) | public documentation | BSD-3-Clause expected | link |

Datasets are synthetic and generated in the notebook. All three resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. The page has one small SVG diagram (target under 30 KB) and no video.

## Risks and open questions
1. The timing demo can vary on shared CPUs; it is printed, never asserted. Confirm it is worth keeping.
2. `inspect.getsource` check for "no for loop" is strict; a learner might use a comprehension. The hint will say "no loops or comprehensions"; `inspect.getsource` on a notebook-defined function must be confirmed to work under `kb validate-notebooks --execute`, else the check falls back to comparing results only. Confirm.
3. NumPy version: the local environment has NumPy 2.5; Colab may differ. Only long-stable APIs are used.
4. Broadcasting is introduced only in the simplest (n, 1) with (n, m) case; deeper rules are linked, not taught.

## Owner approval
Pending.
