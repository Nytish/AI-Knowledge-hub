---
lesson_id: M02-L04
title: Filtering and grouping
module: M02
brief_status: approved
outcomes: [OUT-M02-04]
objectives:
  - "You will be able to filter DataFrame rows with boolean conditions combined by &, | and ~, and with isin and between."
  - "You will be able to group rows with groupby and compute one or several aggregates (sum, mean, count, size) per group, including named aggregation with agg."
  - "You will be able to answer a business question by chaining filter, groupby, aggregate and sort_values, and return a tidy result table."
prerequisites: [M02-L03]
recommended: []
duration_minutes: 80
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "Sales transactions from a small chain of grocery shops in four cities (for example Pune, Nairobi, Lima and Manila): date, city, store, product category, units and unit price."
  alternatives:
    - region: india
      description: "Wholesale crop prices from several mandis across states: which state had the highest average tomato price in the monsoon months?"
    - region: global
      description: "Bus route punctuality by route and hour: which routes are late most often during the morning peak?"
datasets:
  - name: "Synthetic grocery transactions (1 000 rows)"
    source: "Generated in the notebook with np.random.default_rng(12): random dates in one year, 4 cities x 2 stores, 5 categories with category-specific price ranges and Poisson units; invented values"
    license_status: synthetic-original
  - name: "Synthetic mandi prices (240 rows)"
    source: "Generated in the notebook with np.random.default_rng(5): 3 states x 4 mandis x 2 crops x 10 months with a seasonal pattern plus noise; not real market data"
    license_status: synthetic-original
resources_to_verify: [RES-PANDAS-INTRO-SUBSET, RES-PANDAS-GROUPBY]
misconceptions:
  - "Writing df[df.city == 'Pune' and df.units > 5]: Python's and fails on Series; use & with brackets around each condition."
  - "Expecting groupby to return a table immediately; df.groupby('city') is a lazy object until an aggregate is applied."
  - "Confusing count (non-missing values per column) with size (rows per group)."
  - "Forgetting that the grouped columns become the index; reset_index() (or as_index=False) turns them back into ordinary columns."
  - "Filtering after aggregating when the question needs filtering before (or the reverse), e.g. 'average of large orders' versus 'cities whose average is large'."
exercise_plan:
  warm-up: "Select transactions in Pune or Nairobi with units of at least 5 using isin and &. Check: len(big_orders) equals the reference count and set(big_orders['city']) <= {'Pune', 'Nairobi'} and big_orders['units'].min() >= 5. (Objective 1)"
  practice: "Compute revenue = units * unit_price, then a table by_city with total_revenue and n_orders per city using named aggregation, sorted by total_revenue descending. Check: list(by_city.columns) == ['total_revenue', 'n_orders'], by_city.index[0] equals the reference top city, and by_city['n_orders'].sum() == 1000. (Objective 2)"
  challenge: "Using the mandi data, answer: 'In June to September, which state had the highest average tomato price, and by how much did it exceed the lowest state?' Return answer = (state, gap) with gap rounded to 2 decimals. Check: answer equals the reference tuple computed from the seeded data. (Objective 3)"
quiz_focus:
  - "Which filter is valid: df[(df.a > 1) & (df.b < 5)] or df[df.a > 1 and df.b < 5]? (single-choice) -- objective 1"
  - "Predict the output of a 4-row DataFrame grouped by a column and .size() (predict-output, executed by the validator) -- objective 2"
  - "count versus size on a group with one missing value (single-choice) -- objective 2"
  - "Order the steps to answer 'top category by revenue in March' (ordering: filter, group, aggregate, sort) -- objective 3"
  - "Where does the city column go after df.groupby('city')['units'].sum()? (single-choice; index versus column) -- objective 2 and 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas]
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
  - "The split-apply-combine diagram has a full text description and is repeated as three small printed tables (split, apply, combine)."
  - "Results are text tables; no plots are required, so no information depends on colour."
  - "Code is always text; the lesson is readable on a phone, and running the notebook is easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M02-L04 Filtering and grouping

## Summary
After this lesson a learner can keep only the rows they need and summarise data per group, which answers most everyday data questions ("which city sells most?"). It follows cleaning (M02-L03) because aggregates are only meaningful on cleaned data, and it prepares merging (M02-L05) and descriptive statistics (M03-L01).

## Learner profile and prerequisites
- Arrives knowing DataFrame loading, inspection and `.loc` (M02-L02), cleaning missing values (M02-L03), and boolean masks with `&`/`|` on NumPy arrays (M02-L01).
- Saw `groupby().transform` once as a given pattern in M02-L03; this lesson explains grouping from the start.
- Must not assume: SQL, pivot tables, or multi-level indexes (avoided except one short note).

## Learning objectives
1. Filter with combined conditions, `isin` and `between`. Evidence: warm-up; quiz q1.
2. Group and aggregate, including named `agg`. Evidence: practice; quiz q2, q3, q5.
3. Chain filter, group, aggregate and sort to answer a question. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (global):** grocery transactions in four cities on several continents (worked example, warm-up, practice).
- **Alternative (India):** mandi crop prices by state and month (challenge); synthetic.
- **Alternative (global):** bus route punctuality by hour (used in one quiz scenario).

## Teaching sequence
1. **Hook (5 min):** "Which city earned most from fruit in March?" cannot be read off 1 000 rows.
2. **Filtering (15 min):** masks, `&`, `|`, `~`, brackets, `isin`, `between`; count the result each time.
3. **Grouping intuition (10 min):** split-apply-combine diagram with text description.
4. **Worked example (20 min):** `groupby(...).sum()`, `size()` versus `count()`, `agg(total=('revenue', 'sum'), n=('revenue', 'size'))`, `reset_index`, `sort_values`.
5. **Chaining (5 min):** one readable chain with one step per line; filter before or after grouping.
6. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. The "Common mistakes" section covers `and` versus `&`, lazy groupby, `count` versus `size`, the index after grouping, and filter order.

## Exercise plan
- **Warm-up (obj. 1):** filter with `isin` and a numeric condition; check count and contents.
- **Practice (obj. 2):** named aggregation per city, sorted; check columns, top city and total count.
- **Challenge (obj. 3):** answer a seasonal price question with a full chain; check the returned tuple.
All values are reproducible from the seeds; checks have teaching hints.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q1), objective 2 (q2, q3, q5), objective 3 (q4, q5). q2 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas` (preinstalled in Colab); no files, no downloads.
- First code cell builds both synthetic tables from the generators in `datasets`.
- Cells: setup and data, filtering, grouping, chaining, three exercise pairs, quiz, summary. Runtime under 15 s.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-PANDAS-INTRO-SUBSET -- pandas tutorial: How do I select a subset of a DataFrame? (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-PANDAS-GROUPBY -- pandas user guide: Group by: split-apply-combine (proposed) | public documentation | BSD-3-Clause expected | link |

Datasets are synthetic and generated in the notebook. Both resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. One small SVG diagram; no video.

## Risks and open questions
1. `pivot_table` is a natural next step but is left out to keep one idea at a time; confirm or add as an optional extra.
2. City names from several continents are only labels; no claims about real sales are made, and the lesson says so.
3. `query()` strings are not taught (masks only) to avoid two syntaxes; confirm.

## Owner approval
Pending.
