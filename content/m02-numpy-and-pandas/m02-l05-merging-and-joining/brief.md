---
lesson_id: M02-L05
title: Merging and joining
module: M02
brief_status: approved
outcomes: [OUT-M02-04]
objectives:
  - "You will be able to combine two DataFrames on a key column with pd.merge and predict the number of rows produced by inner, left, right and outer joins."
  - "You will be able to detect join problems (unmatched keys, duplicate keys, different key names or dtypes) using indicator=True, validate= and row counts before and after."
  - "You will be able to stack tables with the same columns using pd.concat and then merge and aggregate the combined data to answer a question."
prerequisites: [M02-L04]
recommended: []
duration_minutes: 80
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: "Monthly crop prices per mandi (mandi code, month, crop, price) joined to a mandi lookup table (mandi code, name, state), to compare prices by state; one mandi code is missing from the lookup."
  alternatives:
    - region: global
      description: "An online shop: an orders table joined to a products table (product id, name, category) and a customers table, where one product id appears twice in the products table by mistake."
    - region: global
      description: "Quarterly sales files from two regions with identical columns, stacked into one table with pd.concat before analysis."
datasets:
  - name: "Synthetic mandi prices and mandi lookup tables"
    source: "Generated in the notebook with np.random.default_rng(21): 6 mandi codes in 3 states, 12 months, 2 crops; the lookup deliberately omits one code; not real market data"
    license_status: synthetic-original
  - name: "Synthetic online-shop orders, products and customers tables"
    source: "Written in the notebook (products and customers by hand, 20 rows) and generated with np.random.default_rng(4) (300 orders); one duplicated product id inserted on purpose"
    license_status: synthetic-original
resources_to_verify: [RES-PANDAS-INTRO-COMBINE, RES-PANDAS-MERGING]
misconceptions:
  - "Expecting a merge never to change the number of rows; duplicate keys in the right table multiply rows, and an inner join silently drops unmatched rows."
  - "Assuming the default join is left; pd.merge defaults to how='inner'."
  - "Merging on columns with different dtypes (int 101 versus text '101') and expecting matches; the dtypes must agree."
  - "Using pd.concat to add columns from another table; concat stacks rows by position and labels, merge matches rows by key."
  - "Thinking NaN after a left join means bad source data; it means the key had no match on the right."
exercise_plan:
  warm-up: "Left-join the mandi prices to the lookup on mandi_code. Check: len(merged) == len(prices), and merged['state'].isna().sum() equals the number of price rows for the missing mandi code. (Objective 1)"
  practice: "Merge orders with products using indicator=True and validate='many_to_one'. The starter raises MergeError because of the duplicate product id; remove the duplicate first, then merge. Check: len(orders_products) == len(orders), (orders_products['_merge'] == 'both').all(), and products_clean['product_id'].is_unique. (Objective 2)"
  challenge: "Stack the two regional quarterly sales tables with pd.concat (ignore_index=True), merge with products, and build revenue_by_category sorted descending. Check: the stacked length equals the sum of the parts, list(revenue_by_category.index) equals the reference order, and the total revenue matches the reference to 2 decimals. (Objective 3)"
quiz_focus:
  - "Left table 5 rows, right table has keys matching 3 of them once each: how many rows from an inner and from a left join? (single-choice) -- objective 1"
  - "Predict the length of a merge where one key appears twice on the right (predict-output, executed by the validator) -- objective 2"
  - "What does validate='one_to_one' do when the right key is duplicated? (single-choice) -- objective 2"
  - "Two files with the same columns for January and February: concat or merge? (scenario) -- objective 3"
  - "Which join keeps every order even if the product is unknown? (single-choice; left versus inner) -- objective 1"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas]
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
  - "The join diagram (two small tables and the four join results) is given as text tables with row counts, not as overlapping coloured circles; any figure has a full text description."
  - "No information depends on colour; code is always text."
  - "Readable on a phone; running the notebook is easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M02-L05 Merging and joining

## Summary
After this lesson a learner can combine information from several tables safely: match rows by key, stack similar tables, and catch the silent errors joins cause. It follows filtering and grouping (M02-L04) because merged data is usually aggregated next, and it prepares SQL joins (M02-L06).

## Learner profile and prerequisites
- Arrives knowing filtering, `groupby` with named aggregation and `sort_values` (M02-L04), cleaning (M02-L03) and dtype fixes (M02-L02).
- Must not assume: relational database theory, SQL, or set notation.
- Uses `try`/`except` from M01-L07 once, to show a `MergeError` without stopping the notebook.

## Learning objectives
1. Merge on a key and predict row counts for each join type. Evidence: warm-up; quiz q1, q5.
2. Detect and fix join problems with `indicator`, `validate` and row counts. Evidence: practice; quiz q2, q3.
3. Stack with `concat`, then merge and aggregate. Evidence: challenge; quiz q4.

## Context examples
- **Primary (India):** mandi prices joined to a mandi-to-state lookup (worked example, warm-up); synthetic.
- **Alternative (global):** an online shop's orders, products and customers with a duplicated product id (practice).
- **Alternative (global):** two regional quarterly sales files stacked with `concat` (challenge).

## Teaching sequence
1. **Hook (5 min):** prices know the mandi code, not the state; the state lives in another table.
2. **Intuition (10 min):** two tiny tables (4 rows each) and the four join results shown as text tables with row counts.
3. **Worked example (20 min):** `pd.merge(how=..., on=...)`, `left_on/right_on`, `indicator=True`, matching dtypes.
4. **Join problems (15 min):** duplicate keys multiply rows; `validate='many_to_one'` raises `MergeError` (caught with `try`/`except`); a row-count checklist before and after every merge.
5. **Stacking (5 min):** `pd.concat(..., ignore_index=True)` versus merge.
6. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. The "Common mistakes" section covers row multiplication, the inner default, dtype mismatch, concat versus merge, and NaN after a left join.

## Exercise plan
- **Warm-up (obj. 1):** left join; check row count and unmatched count.
- **Practice (obj. 2):** fix a duplicate key so `validate` passes; check length, `_merge` values and uniqueness. The starter's failing merge is wrapped in `try`/`except` so the notebook runs top to bottom.
- **Challenge (obj. 3):** concat, merge, aggregate, sort; check lengths, order and total.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q1, q5), objective 2 (q2, q3), objective 3 (q4). q2 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas` (preinstalled in Colab); no files, no downloads.
- First code cell builds all tables (generators in `datasets`); the tiny 4-row intuition tables are written by hand.
- Cells: setup and data, intuition tables, worked example, join problems, stacking, three exercise pairs, quiz, summary. Runtime under 15 s.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-PANDAS-INTRO-COMBINE -- pandas tutorial: How to combine data from multiple tables (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-PANDAS-MERGING -- pandas user guide: Merge, join, concatenate and compare (proposed) | public documentation | BSD-3-Clause expected | link |

Datasets are synthetic and generated in the notebook. Both resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. Venn-style join diagrams are avoided because they rely on colour and mislead about duplicates.

## Risks and open questions
1. `DataFrame.join` (index-based) is mentioned only in one sentence; confirm that teaching `pd.merge` alone is enough.
2. Difficulty is set to intermediate because of the row-count reasoning; confirm.
3. The many-to-many case is shown once as a warning, not practised.

## Owner approval
Pending.
