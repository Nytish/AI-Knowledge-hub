---
lesson_id: M03-L04
title: Scaling and feature engineering
module: M03
brief_status: approved
outcomes: [OUT-M03-03]
objectives:
  - "You will be able to standardise and min-max scale numeric columns with scikit-learn's StandardScaler and MinMaxScaler (fit, then transform), and verify the resulting means, standard deviations or ranges."
  - "You will be able to encode a categorical column as numbers with one-hot encoding (pd.get_dummies or OneHotEncoder) and explain why simply numbering categories can mislead a model."
  - "You will be able to create new features from existing columns (ratios, date parts, a log transform of a skewed column) and justify each one in a sentence."
prerequisites: [M03-L01, M02-L03]
recommended: []
duration_minutes: 80
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: "Flat rental listings in four Indian cities: area in square feet, number of bedrooms, floor, city, listing date and monthly rent in rupees; area and rent are on very different scales and rent is right-skewed."
  alternatives:
    - region: global
      description: "Used-car listings: age in years, kilometres driven, fuel type and price; kilometres dwarf age unless scaled."
    - region: global
      description: "Smart-meter readings with a timestamp, from which hour of day and weekday/weekend features are derived."
datasets:
  - name: "Synthetic flat rental listings (500 rows, 4 cities)"
    source: "Generated in the notebook with np.random.default_rng(55): area from a log-normal distribution, bedrooms linked to area, city-level price multipliers, rent = f(area, bedrooms, city) x log-normal noise, random listing dates in one year; invented values, not real rental data"
    license_status: synthetic-original
  - name: "Synthetic used-car listings (300 rows)"
    source: "Generated in the notebook with np.random.default_rng(56); invented values"
    license_status: synthetic-original
resources_to_verify: [RES-SKLEARN-PREPROCESSING, RES-SKLEARN-SCALING-EXAMPLE]
misconceptions:
  - "Thinking scaling changes the shape of the distribution or removes outliers; standardising only shifts and stretches, so skew and outliers remain."
  - "Calling fit_transform on every new batch of data; the scaler must be fitted once and reused with transform (the leakage reason follows in M03-L05)."
  - "Encoding cities as 1, 2, 3, 4 and assuming this is harmless; it tells a model that city 4 is 'more' than city 1."
  - "Believing more features is always better; one-hot on a column with many categories creates many sparse columns, and duplicate information adds noise."
  - "Applying np.log to a column with zeros or negative values; np.log1p or a check comes first."
exercise_plan:
  warm-up: "Standardise area_sqft and rent with StandardScaler. Check: the scaled array has shape (500, 2), np.allclose(scaled.mean(axis=0), 0, atol=1e-9), np.allclose(scaled.std(axis=0), 1, atol=1e-9), and scaler.mean_ equals the column means. (Objective 1)"
  practice: "One-hot encode city with pd.get_dummies(prefix='city', dtype=int) and join it to the numeric columns. Check: the four city_ columns exist, each row sums to 1 across them, and the frame has the reference number of columns. (Objective 2)"
  challenge: "Write add_features(df) that returns a new frame with rent_per_sqft, listing_month (1-12), is_ground_floor (bool) and log_rent = np.log(rent), leaving df unchanged. Check: column names and dtypes, values against the reference for 3 given rows, log_rent skew (pandas .skew()) smaller in absolute value than rent skew, and the input frame unchanged. (Objective 3)"
quiz_focus:
  - "After StandardScaler, what are the mean and standard deviation of each column? (single-choice) -- objective 1"
  - "Predict the output of MinMaxScaler().fit_transform([[10], [20], [30]]) (predict-output, executed by the validator) -- objective 1"
  - "Why is coding cities as 1-4 a problem for many models? (single-choice; false order) -- objective 2"
  - "How many columns does one-hot encoding create for a column with 4 categories (without drop)? (single-choice) -- objective 2"
  - "Which new feature best captures 'value for money' in rental data? (scenario; rent per square foot) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas, matplotlib, scikit-learn]
  colab_primer: false
  estimated_runtime_seconds: 25
accessibility:
  - "The before/after scaling figure (two histograms) has alt text and a printed table of mean, standard deviation, min and max before and after."
  - "The figure uses one colour-blind-safe colour per panel with panel titles; no information depends on colour."
  - "The one-hot encoding idea is shown as a small printed table (city column turned into four 0/1 columns), not only as a picture."
  - "Readable on a phone; running the notebook is easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M03-L04 Scaling and feature engineering

## Summary
After this lesson a learner can put numeric columns on comparable scales, turn categories into numbers safely, and create useful new columns. It follows descriptive statistics (M03-L01) and cleaning (M02-L03) because scaling uses means and standard deviations and needs complete data, and it prepares splitting and leakage (M03-L05).

## Learner profile and prerequisites
- Arrives knowing mean, standard deviation, skew in words (M03-L01), missing-value cleaning (M02-L03), and pandas selection and grouping (M02).
- This is the first scikit-learn lesson: the fit/transform idea is introduced here from scratch. No model is trained yet.
- Must not assume: what a model is internally, or linear algebra beyond M00-L03.

## Learning objectives
1. Scale with StandardScaler and MinMaxScaler and verify results. Evidence: warm-up; quiz q1, q2.
2. One-hot encode and explain the false-order problem. Evidence: practice; quiz q3, q4.
3. Engineer and justify new features. Evidence: challenge; quiz q5.

## Context examples
- **Primary (India):** flat rental listings in four cities (worked example and all exercises); synthetic.
- **Alternative (global):** used-car listings, where kilometres dwarf age (motivates scaling).
- **Alternative (global):** smart-meter timestamps turned into hour and weekday features (date-part example).

## Teaching sequence
1. **Hook (5 min):** a distance between two flats computed from area and bedrooms is almost entirely area; is that fair?
2. **Scaling (20 min):** z-score formula in words; `StandardScaler` and `MinMaxScaler`; fit learns numbers (`mean_`, `scale_`), transform applies them; scaling does not remove skew.
3. **Encoding (15 min):** label numbering versus one-hot; `pd.get_dummies` and `OneHotEncoder(handle_unknown='ignore')`.
4. **Feature engineering (10 min):** ratios, date parts, `np.log`/`np.log1p` for skew; one-sentence justification for each.
5. **Practice and quiz (30 min).**

## Common misconceptions
See the front matter. The "fit once, transform many" point is introduced here and explained fully as leakage in M03-L05.

## Exercise plan
- **Warm-up (obj. 1):** standardise two columns; check shape, means, standard deviations and fitted attributes.
- **Practice (obj. 2):** one-hot encode city; check column names, row sums and width.
- **Challenge (obj. 3):** a pure function adding four features; check names, dtypes, sample values, reduced skew and no mutation.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q1, q2), objective 2 (q3, q4), objective 3 (q5). q2 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas`, `matplotlib`, `scikit-learn` (all preinstalled in Colab); no downloads.
- First code cell builds both datasets (generators in `datasets`).
- Cells: setup, scaling with before/after histograms and printed table, encoding, feature engineering, three exercise pairs, quiz, summary. Runtime under 25 s.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-SKLEARN-PREPROCESSING -- scikit-learn User Guide: Preprocessing data (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-SKLEARN-SCALING-EXAMPLE -- scikit-learn example: Importance of Feature Scaling (proposed) | public documentation | BSD-3-Clause expected | link (optional further reading; uses models taught later) |

Datasets are synthetic and generated in the notebook. Both resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. One two-panel figure (PNG under 80 KB); all its information is also printed.

## Risks and open questions
1. Scaling is motivated by "distance between rows" without a model; showing a model's sensitivity is left to M03-L05/M04. Confirm.
2. `pd.get_dummies` dtype defaults changed across pandas versions (bool versus uint8); the exercise passes `dtype=int` explicitly.
3. Feature hashing, target encoding and polynomial features are out of scope; confirm.
4. Rental-price relationships are invented for teaching and the lesson says so; no claim about real markets.

## Owner approval
Pending.
