---
lesson_id: M02-L02
title: Importing and inspecting DataFrames
module: M02
brief_status: approved
outcomes: [OUT-M02-02]
objectives:
  - "You will be able to load a CSV file into a pandas DataFrame with pd.read_csv, including choosing the separator and parsing a date column."
  - "You will be able to inspect a DataFrame with shape, head, dtypes, info and describe, and state how many rows, columns and missing values it has."
  - "You will be able to select columns and rows by label and position (df[col], .loc, .iloc) and fix a column whose dtype was read wrongly."
prerequisites: [M02-L01, M01-L07]
recommended: []
duration_minutes: 75
difficulty: beginner
context_examples:
  primary:
    region: india
    description: "A railway punctuality log: one row per train run with 7 columns: train number, route, departure date, arrival delay in minutes, distance in km, number of coaches and a weekend flag."
  alternatives:
    - region: global
      description: "A city bike-share export: trip id, start station, start time, duration in minutes and member type, saved with semicolons as separators (common in European exports)."
    - region: global
      description: "A weather station CSV where one numeric column arrives as text because a few readings say 'n/a'."
datasets:
  - name: "Synthetic railway punctuality log (200 rows)"
    source: "Generated in the notebook with np.random.default_rng(2024): invented train numbers and routes, delays from a gamma distribution, written to a CSV in a temporary folder (tempfile) and read back; illustrative values, not real railway data"
    license_status: synthetic-original
  - name: "Synthetic bike-share export (50 rows, semicolon-separated)"
    source: "Generated in the notebook with np.random.default_rng(11) and written to a temporary CSV with sep=';'"
    license_status: synthetic-original
  - name: "Synthetic weather CSV (60 days, rain_mm with some 'n/a' entries)"
    source: "Generated in the notebook with np.random.default_rng(12): gamma rainfall, then a few values replaced by the text 'n/a' before writing to a temporary CSV"
    license_status: synthetic-original
resources_to_verify: [RES-PANDAS-INTRO-TABLES, RES-PANDAS-INTRO-READ-WRITE, RES-PANDAS-DOCS]
misconceptions:
  - "Assuming read_csv guesses everything correctly: a semicolon-separated file loads as one column, and dates stay as text unless parse_dates is used."
  - "Confusing .loc (labels, end included) with .iloc (positions, end excluded), so df.loc[0:5] returns 6 rows but df.iloc[0:5] returns 5."
  - "Thinking df.shape is a method (df.shape()) or that df.info() returns a value (it prints)."
  - "Reading describe() as covering all columns; by default it summarises numeric columns only."
  - "Expecting a numeric column with one 'n/a' entry to be numeric; it is read as text until na_values or pd.to_numeric(errors='coerce') is used."
exercise_plan:
  warm-up: "Read the railway CSV into trains with parse_dates=['departure_date']; store n_rows, n_cols from trains.shape. Check: (n_rows, n_cols) == (200, 7) and pd.api.types.is_datetime64_any_dtype(trains['departure_date']). (Objective 1)"
  practice: "Read the semicolon-separated bike-share file correctly, then record n_missing = the total number of missing values and mean_duration = the mean trip duration. Check: bikes.shape == (50, 5), n_missing equals the reference count, and round(mean_duration, 2) equals the reference value. (Objectives 1 and 2)"
  challenge: "The weather file's rain_mm column was read as text because of 'n/a' entries. Convert it to numbers (n/a becomes missing), then use .loc to build wet_days = the date and rain_mm columns of rows where rain_mm > 10. Check: pd.api.types.is_float_dtype(weather['rain_mm']), list(wet_days.columns) == ['date', 'rain_mm'], and len(wet_days) equals the reference count. (Objective 3)"
quiz_focus:
  - "How many rows does df.loc[0:5] return versus df.iloc[0:5] on a default index? (single-choice; label vs position) -- objective 3"
  - "A file uses ';' between values; what does pd.read_csv(path) produce? (single-choice; separator) -- objective 1"
  - "Predict the output of df.shape for a given 3-row, 2-column DataFrame (predict-output, executed by the validator) -- objective 2"
  - "Which call shows non-null counts and dtypes for every column? (single-choice; info vs describe) -- objective 2"
  - "A column contains '12', '7', 'n/a': what is its dtype after read_csv with default options, and how do you fix it? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas]
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
  - "No plots; DataFrame outputs are shown as text tables, and the lesson explains how to read them column by column."
  - "The diagram 'a DataFrame is columns (Series) that share an index' has a full text description."
  - "No information is carried by colour alone; code is always text, never a screenshot."
  - "Readable on a phone; wide tables scroll horizontally, so running the notebook is easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M02-L02 Importing and inspecting DataFrames

## Summary
After this lesson a learner can load a CSV file into pandas, check what they actually loaded, and select the rows and columns they need. It follows NumPy arrays (M02-L01) because a DataFrame is a table of labelled array columns, and it is the entry point for all later data lessons.

## Learner profile and prerequisites
- Arrives knowing NumPy arrays, dtypes and boolean masks (M02-L01) and reading files with paths and handling errors (M01-L07).
- Must not assume: pandas experience, spreadsheets, or knowledge of CSV dialects and encodings.
- Data files are created by the notebook itself in a temporary folder, so no download or Google Drive is needed.

## Learning objectives
1. Load CSVs with the right separator and date parsing. Evidence: warm-up, practice; quiz q2.
2. Inspect shape, dtypes, missing values and summaries. Evidence: practice; quiz q3 and q4.
3. Select with `[]`, `.loc`, `.iloc` and fix a mis-read dtype. Evidence: challenge; quiz q1 and q5.

## Context examples
- **Primary (India):** a railway punctuality log (worked example and warm-up); synthetic, not real railway data.
- **Alternative (global):** a semicolon-separated bike-share export (practice).
- **Alternative (global):** a weather CSV with 'n/a' text in a numeric column (challenge).

## Teaching sequence
1. **Hook (5 min):** a file of 200 train runs; before any analysis, what is actually in it?
2. **Intuition (10 min):** DataFrame = labelled columns (Series) sharing an index; diagram with text description.
3. **Worked example (25 min):** write the synthetic CSV, `pd.read_csv` with `parse_dates`; `shape`, `head`, `dtypes`, `info`, `describe`, `isna().sum()`; `df['col']`, `df[['a', 'b']]`, `.loc`, `.iloc`.
4. **When reading goes wrong (10 min):** wrong separator, dates as text, numbers as text; fix with `sep`, `parse_dates`, `na_values` or `pd.to_numeric(errors='coerce')`.
5. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. The "Common mistakes" section covers separators, `.loc` versus `.iloc` end points, `describe()` scope and numbers read as text.

## Exercise plan
- **Warm-up (obj. 1):** read with date parsing; check shape and datetime dtype.
- **Practice (obj. 1, 2):** read a semicolon file; check shape, missing count and a mean.
- **Challenge (obj. 3):** convert a text column to numbers and select with `.loc`; check dtype, column list and row count.
Checks assert on shapes, dtypes and values computed from the seeded data; dtype checks use `pd.api.types` helpers so they hold in both pandas 2.x and 3.x.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q2), objective 2 (q3, q4), objective 3 (q1, q5). q3 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas` (preinstalled in Colab); `tempfile` and `pathlib` from the standard library. No downloads, no Drive.
- First code cell generates the three synthetic CSV files (generators in `datasets`) in a `tempfile.TemporaryDirectory`.
- Cells: setup and data, worked example, "when reading goes wrong", three exercise pairs, quiz, summary.
- Estimated runtime under 15 s; outputs cleared in the committed file.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-PANDAS-INTRO-TABLES -- pandas tutorial: What kind of data does pandas handle? (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-PANDAS-INTRO-READ-WRITE -- pandas tutorial: How do I read and write tabular data? (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-PANDAS-DOCS -- pandas Getting started (catalogue: licence-source-verified) | public documentation | BSD-3-Clause | link |

Datasets are synthetic and generated in the notebook. All resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. No images except one small SVG diagram; no video.

## Risks and open questions
1. **pandas 2.x versus 3.x:** the local environment has pandas 3.1 (text columns get the new string dtype); Colab may run 2.x (object dtype). Checks must not assert on 'object' versus 'str'.
2. Encodings (UTF-8 versus others) are mentioned but not practised; confirm this is acceptable.
3. Excel and JSON readers are out of scope (one format, one idea); confirm.

## Owner approval
Pending.
Amendment 2026-11-21 (orchestrator): the missing-value marker is "no data" instead of "n/a" because pandas already treats "n/a" as missing by default (found by the author; D-054 delegated).
