---
lesson_id: M00-L03
title: Vectors and matrices
module: M00
brief_status: approved
outcomes: [OUT-M00-03]
objectives:
  - "You will be able to write a data point as a vector and compute vector addition and multiplication by a number (scalar) component by component."
  - "You will be able to compute the dot product of two vectors of the same length and interpret it as a weighted sum, such as the total of a bill."
  - "You will be able to state the shape of a matrix as rows x columns, decide whether a matrix-vector product is defined, and compute it."
prerequisites: [M00-L02]
recommended: []
duration_minutes: 80
difficulty: beginner
context_examples:
  primary:
    region: india
    description: "A kirana (corner) shop bill (synthetic): quantities of rice, dal and oil as one vector, prices in rupees as another; the dot product is the bill."
  alternatives:
    - region: global
      description: "A point on a map as (east, north) steps: adding a movement vector gives the new position, and scaling it walks further in the same direction."
    - region: global
      description: "Student marks in three subjects as the rows of a matrix; multiplying by a vector of subject weights gives each student's weighted score."
datasets: []
resources_to_verify: [RES-NUMPY-DOCS, RES-NUMPY-QUICKSTART]
misconceptions:
  - "Adding vectors of different lengths; addition needs the same number of components."
  - "Expecting the dot product to be a vector; it is a single number."
  - "Confusing component-by-component multiplication with the dot product (the dot product also sums the products)."
  - "Stating shape as columns x rows; the convention is rows first."
  - "Assuming any matrix can multiply any vector; the number of columns must equal the vector's length."
  - "Assuming A times B equals B times A for matrices."
exercise_plan:
  warm-up: "Objective 1: u = (2, 3), v = (1, 4) are shown in the text. Set s1 = ..., s2 = ... for u + v and t1 = ..., t2 = ... for 3 * u. Check: (s1, s2) == (3, 7) and (t1, t2) == (6, 9)."
  practice: "Objective 2: quantities (2, 1, 3) and prices (40, 120, 150). Set bill = ... as one arithmetic expression. Check: bill == 650."
  challenge: "Objective 3: matrix A has rows (1, 2, 0) and (0, 1, 3); vector x = (4, 5, 6). Set rows = ..., cols = ..., and the two results r1 = ..., r2 = ... of A times x. Check: (rows, cols) == (2, 3) and (r1, r2) == (14, 23)."
quiz_focus:
  - "Result of (1, 2) + (3, 4) (single-choice) -- objective 1"
  - "Is the dot product of (1, 2, 3) and (4, 5, 6) a number or a vector, and what is it? (single-choice; 'dot product is a vector' misconception) -- objective 2"
  - "Predict the output of print(2*4 + 1*5 + 3*1), described as a dot product (predict-output, executed by the validator) -- objective 2"
  - "Shape of a table with 3 students and 4 subjects (single-choice; rows-first convention) -- objective 3"
  - "Can a 2 x 3 matrix multiply a vector of length 2? (true/false) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "Vectors and matrices are written as plain-text tables with labelled rows and columns, never only as images of brackets."
  - "The arrow diagram for vector addition has a full text description giving the start and end coordinates."
  - "Each product is also written out as a sum (2*40 + 1*120 + 3*150), so screen-reader users can follow every step."
  - "Defined terms: vector, component, scalar, dot product, matrix, shape, row, column."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M00-L03 Vectors and matrices

## Summary
Learners meet the two objects that hold all data in machine learning: vectors (a list of numbers describing one thing) and matrices (a table of numbers). They compute sums, scalings, dot products and matrix-vector products by hand, which prepares them for NumPy (M02) and linear models.

## Learner profile and prerequisites
- Needs M00-L02 (formulas, substitution). No linear algebra assumed.
- Must not assume Python lists (M01-L03), loops or NumPy. Vectors appear as written text; exercises ask for numbers or arithmetic expressions only.

## Learning objectives
1. Vector addition and scaling. Evidence: warm-up; quiz q1.
2. Dot product as a weighted sum. Evidence: practice; quiz q2, q3.
3. Shapes and matrix-vector products. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** kirana shop bill (synthetic prices).
- **Alternatives (global):** map movements; weighted marks matrix.

## Teaching sequence
1. Hook (3 min): one bill, written as two lists of numbers. 2. Vectors as data points; components; addition and scaling with arrows (15 min).
3. Dot product as "multiply matching parts, then add" (15 min). 4. Matrices as stacked rows; shape rows x columns (10 min).
5. Matrix-vector product as one dot product per row; when it is defined (15 min). 6. Look-ahead: the same operations in NumPy (text only, 2 min). 7. Exercises and quiz (20 min).

## Common misconceptions
See the front matter; "Common mistakes" covers length mismatch, dot product as a number, shape order and the column-length rule.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). All answers are integers, checked exactly.

## Quiz plan
Five items as in `quiz_focus` (1 + 2 + 2). The predict-output item is executed by the validator.

## Notebook plan
Standard library only (no NumPy in M00, D-053). Cells show vectors and matrices printed as text tables; the learner types arithmetic. Three exercise pairs, quiz, summary. Runs in seconds; fits the in-browser runner.

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-NUMPY-DOCS -- NumPy "absolute basics for beginners" (catalogue) | link, look-ahead | BSD-3-Clause repository licence; link only (catalogue) |
| RES-NUMPY-QUICKSTART -- NumPy quickstart (basic operations, linear algebra) | link, look-ahead | BSD-3-Clause expected (unverified for docs) |
No datasets; all numbers are synthetic.

## Accessibility and low-bandwidth
See the front matter. One small SVG (vector arrows) with text description; no video.

## Risks and open questions
1. Both resources are NumPy documentation (forward-looking, code-heavy). A plain-language linear-algebra explainer with a verifiable open licence was not found on the preferred hosts; owner may add one.
2. Matrix-matrix products are mentioned only (non-commutativity misconception) and taught later where needed. Confirm scope.

## Owner approval
Pending.
