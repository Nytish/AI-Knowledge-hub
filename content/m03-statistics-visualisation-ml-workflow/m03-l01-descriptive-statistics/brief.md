---
lesson_id: M03-L01
title: Descriptive statistics
module: M03
brief_status: approved
outcomes: [OUT-M03-01]
objectives:
  - "You will be able to compute measures of centre (mean, median, mode) and spread (range, variance, standard deviation, quartiles and IQR) with pandas, and explain what each one says about the data."
  - "You will be able to choose between mean and median, and between standard deviation and IQR, for skewed data or data with outliers, and flag outliers with the 1.5 x IQR rule."
  - "You will be able to summarise a numeric column per group with groupby and describe or agg, and write a two-sentence plain-language summary of the result."
prerequisites: [M02-L04, M00-L04]
recommended: []
duration_minutes: 80
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "Food-delivery times in minutes for one week in three cities: most deliveries take 25-40 minutes, but a few take over 2 hours, so the mean and the median tell different stories."
  alternatives:
    - region: india
      description: "Monthly rainfall in millimetres for several districts across a year, where monsoon months make the distribution strongly skewed."
    - region: global
      description: "Household monthly electricity use in kWh, compared between apartments and houses."
datasets:
  - name: "Synthetic delivery times (900 orders, 3 cities)"
    source: "Generated in the notebook with np.random.default_rng(100): log-normal delivery times per city plus 1 percent long delays; invented values"
    license_status: synthetic-original
  - name: "Synthetic district rainfall (6 districts x 12 months)"
    source: "Generated in the notebook with np.random.default_rng(6): gamma-distributed monthly rainfall with a June-September peak; illustrative, not real meteorological data"
    license_status: synthetic-original
resources_to_verify: [RES-PANDAS-INTRO-STATS, RES-PYDOCS-STATISTICS]
misconceptions:
  - "Treating the mean as 'the typical value' even when a few extreme values pull it far from most of the data."
  - "Expecting pandas .std() and NumPy np.std() to agree; pandas uses the sample formula (ddof=1) and NumPy the population formula (ddof=0) by default."
  - "Reading a standard deviation as 'the maximum distance from the mean' rather than a typical spread."
  - "Removing every outlier automatically; an outlier can be a data error or a real and important event (a 3-hour delivery is real)."
  - "Comparing group averages without looking at group sizes or spreads, so a group with 5 rows looks as reliable as one with 500."
exercise_plan:
  warm-up: "For the Pune delivery times, compute mean_t, median_t, std_t (pandas default) and iqr_t = Q3 - Q1. Check: each equals the reference value from the same seed to 2 decimals, and mean_t > median_t (right skew). (Objective 1)"
  practice: "Flag outliers with the 1.5 x IQR rule as a boolean column is_outlier, and compute the mean and median with and without outliers. Check: is_outlier.sum() equals the reference count, and the change in median is smaller than the change in mean (asserted). (Objective 2)"
  challenge: "Build summary = delivery times grouped by city with columns n, median, iqr and pct_over_60 (percentage of orders over 60 minutes), sorted by median, and write summary_text, two sentences naming the slowest city and its median. Check: summary.shape == (3, 4), column names and values match the reference, and summary_text contains the slowest city's name and its median rounded to whole minutes. (Objective 3)"
quiz_focus:
  - "Data 10, 12, 13, 14, 200: which is closer to most values, mean or median? (single-choice; outliers) -- objective 2"
  - "Predict the output of pd.Series([2, 4, 4, 6]).std() versus np.std([2, 4, 4, 6]) (predict-output, executed by the validator; ddof) -- objective 1"
  - "What does an IQR of 15 minutes mean for delivery times? (single-choice; interpretation) -- objective 1"
  - "A district's rainfall is very skewed: which pair best summarises it? (single-choice; median + IQR) -- objective 2"
  - "Two cities' median delivery times are 32 (n=500) and 28 (n=6). Which statement is justified? (scenario; group size) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas, matplotlib]
  colab_primer: false
  estimated_runtime_seconds: 20
accessibility:
  - "The one histogram (delivery times with mean and median marked) has alt text and a printed text summary; the mean and median lines differ in line style (solid versus dashed) and are labelled, not only coloured."
  - "Uses a colour-blind-safe palette (Okabe-Ito or matplotlib's 'tableau-colorblind10' style)."
  - "Formulas are written in plain text and words (for example 'IQR = Q3 - Q1') as well as code."
  - "Readable on a phone; running the notebook is easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M03-L01 Descriptive statistics

## Summary
After this lesson a learner can describe a numeric column with a few well-chosen numbers, pick robust measures when data is skewed, and summarise per group in plain language. It opens M03 because every plot, scaling step and model evaluation that follows is read through these numbers.

## Learner profile and prerequisites
- Arrives knowing pandas filtering and `groupby` with `agg` (M02-L04) and the probability basics of M00-L04 (outcomes, chance, the idea of a distribution).
- Must not assume: inferential statistics (tests, confidence intervals), formulas with sigma notation, or prior plotting (Matplotlib is used only once, with given code, and taught in M03-L02).

## Learning objectives
1. Compute and explain centre and spread. Evidence: warm-up; quiz q2, q3.
2. Choose robust measures and flag outliers with 1.5 x IQR. Evidence: practice; quiz q1, q4.
3. Summarise per group and describe the result in words. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** food-delivery times in three cities (right-skewed, with long delays).
- **Alternative (India):** monthly district rainfall with a monsoon peak (worked example on skew); synthetic.
- **Alternative (global):** household electricity use, used in one quiz scenario.

## Teaching sequence
1. **Hook (5 min):** the average delivery time is well above what most customers experience; which number would you put on the app? (Exact values come from running the seeded data.)
2. **Centre (15 min):** mean, median, mode on a 7-value example by hand, then pandas; why outliers pull the mean.
3. **Spread (15 min):** range, variance, standard deviation (sample versus population, `ddof`), quartiles, IQR, `describe()`.
4. **Outliers and robust choices (10 min):** the 1.5 x IQR rule; error or real event?
5. **Per-group summaries (10 min):** `groupby().agg(...)`, group sizes, writing a two-sentence summary.
6. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. Each has a "Common mistakes" entry; the `ddof` difference is shown running.

## Exercise plan
- **Warm-up (obj. 1):** four statistics for one city; check values and right skew.
- **Practice (obj. 2):** flag IQR outliers and compare mean and median sensitivity; check count and the asserted comparison.
- **Challenge (obj. 3):** per-city summary table and a two-sentence text; check shape, values and that the text names the right city and median.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q2, q3), objective 2 (q1, q4), objective 3 (q5). q2 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas`, `matplotlib` (preinstalled in Colab); no downloads.
- First code cell builds both datasets from the generators in `datasets`.
- Cells: setup, centre, spread, outliers, one histogram (given code, `Agg`-safe; alt text printed beside it), per-group summary, three exercise pairs, quiz, summary. Runtime under 20 s.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-PANDAS-INTRO-STATS -- pandas tutorial: How to calculate summary statistics (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-PYDOCS-STATISTICS -- Python docs: statistics module (proposed) | public documentation | PSF-2.0 expected | link (stdev versus pstdev) |

Datasets are synthetic and generated in the notebook. Both resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. One PNG histogram (target under 60 KB) with alt text; everything it shows is also printed as numbers.

## Risks and open questions
1. Skewness and kurtosis are left out (only "skewed" in words); confirm.
2. A third resource such as a free statistics video course could help visual learners; none is proposed until its licence and access are verified.
3. The 1.5 x IQR rule is a convention, not a law; the lesson says so.

## Owner approval
Pending.
