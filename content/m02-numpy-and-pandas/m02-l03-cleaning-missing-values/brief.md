---
lesson_id: M02-L03
title: Cleaning missing values
module: M02
brief_status: approved
outcomes: [OUT-M02-03]
objectives:
  - "You will be able to find missing values in a DataFrame, including disguised ones such as -999 or empty text, and count them per column with isna().sum()."
  - "You will be able to remove missing values with dropna (choosing rows, columns and subset) and fill them with fillna using a constant, the median or a forward fill."
  - "You will be able to choose and justify a cleaning strategy for a column, and check its effect by comparing row counts and summary statistics before and after."
prerequisites: [M02-L02]
recommended: []
duration_minutes: 75
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "Hourly readings from 3 weather stations over 10 days: temperature, humidity and rainfall, with gaps when a sensor was offline and -999 written by one logger when it failed."
  alternatives:
    - region: india
      description: "A crop survey of farm plots: district, crop, area in hectares and yield in tonnes per hectare, where some plots have no yield recorded yet and some district names are blank."
    - region: global
      description: "A small shop's daily sales sheet where closed days are empty rather than zero, so 'missing' and 'zero sales' mean different things."
datasets:
  - name: "Synthetic weather-station readings (720 rows)"
    source: "Generated in the notebook with np.random.default_rng(3): smooth daily temperature cycle plus noise; then about 5 percent of values set to NaN at random and one station's outage written as -999; illustrative values"
    license_status: synthetic-original
  - name: "Synthetic crop survey (60 plots)"
    source: "Generated in the notebook with np.random.default_rng(8): invented districts and crops, yields from a normal distribution, some yields and district names removed; not real agricultural statistics"
    license_status: synthetic-original
resources_to_verify: [RES-PANDAS-MISSING-DATA, RES-PANDAS-INTRO-SUBSET]
misconceptions:
  - "Believing missing values are always NaN: sentinels like -999, 0 or empty strings must be converted first, or they silently distort the mean."
  - "Expecting df.dropna() to drop only rows with a missing value in the column you care about; without subset= it drops a row if any column is missing."
  - "Thinking df.fillna(0) or df.dropna() changes df in place; they return a new DataFrame that must be assigned."
  - "Filling every gap with 0 or the mean by default, without asking what the value means (closed shop = missing, not zero sales; the median is safer with outliers)."
  - "Comparing with == np.nan to find missing values; NaN is not equal to itself, so isna() is needed."
exercise_plan:
  warm-up: "On the weather data, compute missing_per_col = weather.isna().sum() after replacing -999 with NaN. Check: missing_per_col['temperature'] equals the reference count and (weather == -999).sum().sum() == 0. (Objective 1)"
  practice: "Make two cleaned copies: drop rows where temperature is missing (subset only), and fill rainfall gaps with 0 and humidity gaps with the column median. Check: len(dropped) equals the reference count, filled.isna().sum().sum() == 0 for those columns, and filled['humidity'].median() is unchanged from before filling (within 1e-9). (Objective 2)"
  challenge: "For the crop survey, write clean_survey(df) that converts blank district names to missing, drops plots with no district, and fills missing yield with the median yield of the same crop (groupby + transform is given as a hint in the lesson). Return the cleaned frame and a dict report = {'rows_before', 'rows_after', 'yield_mean_before', 'yield_mean_after'}. Check: no missing values remain, report values match the reference, and the input df is unchanged. (Objective 3)"
quiz_focus:
  - "Predict the output of pd.Series([1, np.nan, 3]).isna().sum() (predict-output, executed by the validator) -- objective 1"
  - "Why does df['x'] == np.nan find nothing? (single-choice; NaN is not equal to itself) -- objective 1"
  - "What does df.dropna() drop when one column has a missing value in 3 rows? (single-choice; any versus subset) -- objective 2"
  - "A shop's closed days are empty in the sales column. Which fill is correct for 'average sales on open days'? (scenario; meaning of missing) -- objective 3"
  - "Median versus mean fill for a column with an extreme outlier: which changes the column less? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas]
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
  - "A missing-value overview is printed as a text table (column, count, percent) instead of a heatmap, so no information depends on colour."
  - "The optional bar chart of missing counts per column uses one colour plus value labels and has a text description."
  - "Code is always text; the lesson is readable on a phone, and running the notebook is easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M02-L03 Cleaning missing values

## Summary
After this lesson a learner can find missing values (including disguised ones), remove or fill them on purpose, and check what the cleaning changed. It follows importing and inspecting (M02-L02) because cleaning starts from `isna()` and `info()`, and it comes before grouping (M02-L04) because gaps change every average.

## Learner profile and prerequisites
- Arrives knowing `read_csv`, `info`, `describe`, `.loc` and dtype fixes (M02-L02), and NumPy masks (M02-L01).
- `groupby` has not been taught yet; the challenge gives `groupby('crop')['yield'].transform('median')` as a ready-made pattern with a short explanation, and M02-L04 teaches it properly.
- Must not assume: statistics beyond mean and median, or imputation methods.

## Learning objectives
1. Detect missing and disguised-missing values and count them. Evidence: warm-up; quiz q1, q2.
2. Use `dropna` and `fillna` with the right options. Evidence: practice; quiz q3.
3. Choose, apply and check a strategy (row counts and statistics before and after). Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (global):** hourly weather-station readings with sensor gaps and a -999 logger value.
- **Alternative (India):** a crop survey with missing yields and blank district names (challenge); synthetic.
- **Alternative (global):** a shop's sales sheet where empty means closed, used to discuss the meaning of missing (quiz q4).

## Teaching sequence
1. **Hook (5 min):** the station's mean temperature is -42 degrees; why? (-999 values).
2. **Intuition (10 min):** three kinds of gaps: true NaN, sentinels, empty text; "missing" carries meaning.
3. **Worked example (25 min):** `replace(-999, np.nan)`, `isna().sum()`, percentages; `dropna` with `how` and `subset`; `fillna` with constant, median and `ffill` for time order; assigning results.
4. **Choosing a strategy (10 min):** a small decision table (drop, fill constant, fill median, forward fill) with a before/after comparison.
5. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. Each gets a "Common mistakes" entry with a two-line fix; `== np.nan` is shown running and returning nothing.

## Exercise plan
- **Warm-up (obj. 1):** convert -999 and count gaps; check counts.
- **Practice (obj. 2):** drop with subset and fill per column; check row count, no gaps, median unchanged.
- **Challenge (obj. 3):** a cleaning function that returns a report; check report values, no gaps, input not mutated.
All checks assert on values computed from the seeded data, with teaching hints.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q1, q2), objective 2 (q3), objective 3 (q4, q5). q1 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas` (preinstalled in Colab); no files written, no downloads.
- Data built in the first code cell from the seeded generators in `datasets`; gaps are inserted with a seeded mask, so counts are fixed.
- Cells: setup and data, worked example, strategy table, three exercise pairs, quiz, summary. Runtime under 15 s.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-PANDAS-MISSING-DATA -- pandas user guide: Working with missing data (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-PANDAS-INTRO-SUBSET -- pandas tutorial: How do I select a subset of a DataFrame? (proposed) | public documentation | BSD-3-Clause expected | link |

Datasets are synthetic and generated in the notebook. Both resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. No images are required; the page stays text-only and light.

## Risks and open questions
1. pandas 3.x changes some missing-value behaviour (string columns use NaN; `NA` versus `NaN`); the lesson uses `np.nan` and `isna()`, which behave the same in 2.x and 3.x for float columns. Re-check against Colab's pandas version.
2. Model-based imputation (e.g. scikit-learn `SimpleImputer`) is deferred to M03-L06 pipelines; confirm.
3. Using `groupby().transform` before M02-L04 is a forward reference; alternative is to fill with the overall median. Confirm.

## Owner approval
Pending.
