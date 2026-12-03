---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M02-L03"
title: "Cleaning missing values"
module: "M02"
objectives:
  - "You will be able to find missing values in a DataFrame, including disguised ones such as -999 or empty text, and count them per column with isna().sum()."
  - "You will be able to remove missing values with dropna (choosing rows, columns and subset) and fill them with fillna using a constant, the median or a forward fill."
  - "You will be able to choose and justify a cleaning strategy for a column, and check its effect by comparing row counts and summary statistics before and after."
duration_minutes: 75
difficulty: beginner
prerequisites: ["M02-L02"]
outcomes: ["OUT-M02-03"]
context_example: {region: global, description: "Hourly readings from 3 weather stations over 10 days: temperature, humidity and rainfall, with gaps when a sensor was offline and -999 written by one logger when it failed."}
resources: ["RES-PANDAS-MISSING-DATA", "RES-PANDAS-INTRO-SUBSET"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Cleaning missing values

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m02-numpy-and-pandas/m02-l03-cleaning-missing-values/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M02-L02 (importing and inspecting DataFrames); boolean masks from M02-L01 are used too.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser (not available for this lesson).** The in-browser Python runner is available for lessons that use only standard Python. This lesson needs libraries (NumPy and pandas), so use option 3 (Colab or local Jupyter).
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account; NumPy and pandas are already installed there), or download it and run it in Jupyter on your own computer (needs Python, NumPy and pandas: `pip install numpy pandas`). It runs on any CPU in a few seconds, writes no files and downloads nothing.

Reading works on a phone. Running the notebook is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to find missing values in a DataFrame, including disguised ones such as -999 or empty text, and count them per column with isna().sum().
2. You will be able to remove missing values with dropna (choosing rows, columns and subset) and fill them with fillna using a constant, the median or a forward fill.
3. You will be able to choose and justify a cleaning strategy for a column, and check its effect by comparing row counts and summary statistics before and after.

## Why it matters
Three weather stations send a reading every hour for 10 days: temperature, humidity and rainfall. Sometimes a sensor is offline and the value is simply missing. One logger is worse: when it fails, it writes the number `-999` instead of a temperature. You compute the mean temperature per station, and one station comes out at **-51.5 degrees**. Nothing that cold happened; the `-999` values were averaged as if they were real.

Real datasets almost always have gaps. If you ignore them, or remove and fill them without thinking, your averages, your charts and later your machine-learning models are quietly wrong. This lesson shows how to **find** every gap, including disguised ones, how to **remove** or **fill** gaps on purpose, and how to **check** what your cleaning changed.

*All tables in this lesson are synthetic: the notebook invents them with fixed seeds. They are illustrative, not real weather or agricultural data.*

## Intuition first
A missing value is a cell where the true value is **unknown**. pandas marks a known gap with `NaN` ("not a number"). But gaps arrive in three disguises:

1. **A true gap, `NaN`.** pandas knows it is missing. `isna()` finds it.
2. **A sentinel.** A code number that *means* "no value", such as `-999`, `-99` or sometimes `0`. To pandas it is an ordinary number, so it goes into every mean.
3. **Empty text, `""`.** A blank name or label. To pandas it is a piece of text, not a gap.

So the first job is always to turn disguised gaps into `NaN`. Only then can pandas count them, skip them or fill them.

![Three boxes: NaN, which isna() sees; -99, a sentinel that isna() does not see; and empty text, which isna() does not see. Arrows show that replace() turns the last two into NaN, after which isna().sum() counts every gap.](three-kinds-of-gaps.svg)

**Text description of the diagram.** Three boxes in a row. Box 1: `NaN`, a true gap, "isna() sees it: YES". Box 2: `-99`, a sentinel code, "isna() sees it: NO". Box 3: `""`, empty text, "isna() sees it: NO". Arrows from boxes 2 and 3 go down to a dashed box with `replace(-99, np.nan)` and `replace("", np.nan)` (the codes from the worked example). An arrow from box 1 and an arrow from the dashed box meet at a final box: "NaN everywhere: now isna().sum() counts every gap. Then choose per column: leave, drop or fill."

The second idea: **a gap carries meaning**. An empty rainfall cell might mean "the gauge was broken" (unknown) or "no rain fell" (zero). An empty sales cell might mean "the shop was closed". The right treatment depends on that meaning, so there is no single correct cleaning method. You choose one per column, and then you check its effect.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed (pandas 3.1; pandas 2.2 printed the same values).

### Step 1 -- the hook: a station colder than the Arctic?
The notebook's first code cell builds the tables. `weather` has 720 rows: 3 stations x 10 days x 24 hours. Here is the mean temperature per station. (`groupby` is taught in M02-L04; here it simply gives one mean per station.)

```python
print(weather.groupby("station")["temperature"].mean().round(1))
```

```text
station
A    17.9
B    15.1
C   -51.5
Name: temperature, dtype: float64
```

Station C is not colder than the others: its broken logger wrote `-999`, and pandas averaged those values as real temperatures. You will clean `weather` in the exercises. To learn the tools, the worked example uses a much smaller table.

### Step 2 -- look at a small table
`demo` has 12 hourly readings from one station. Its logger writes `-99` (not `-999`) when it fails, and the `observer` column is empty text when nobody signed.

```python
demo
```

```text
    hour  temperature  humidity  rainfall observer
0      6         11.2      88.0       0.0     Asha
1      7         11.8      86.0       0.0     Asha
2      8          NaN      85.0       0.2         
3      9         13.5       NaN       NaN     Asha
4     10         14.9      79.0       0.0    Tomas
5     11        -99.0     -99.0     -99.0         
6     12        -99.0     -99.0     -99.0         
7     13         17.8      70.0       NaN    Tomas
8     14          NaN      69.0       0.0    Tomas
9     15         18.4       NaN       0.0         
10    16         18.1      68.0       1.4    Tomas
11    17         17.0      71.0       0.6    Tomas
```

`isna()` marks every `NaN` with `True`, and `.sum()` counts them per column (M02-L02). But it does not see the `-99` values or the empty names:

```python
print(demo.isna().sum())
```

```text
hour           0
temperature    2
humidity       2
rainfall       2
observer       0
dtype: int64
```

### Step 3 -- turn disguised gaps into NaN
`replace(old, new)` returns a **new** DataFrame in which every `old` value becomes `new`. `np.nan` is NumPy's way to write `NaN`. The original table is not changed, so assign the result to a name.

```python
clean = demo.replace(-99.0, np.nan)
clean = clean.replace("", np.nan)
counts = clean.isna().sum()
percent = (counts / len(clean) * 100).round(1)
print(pd.DataFrame({"missing": counts, "percent": percent}))
```

```text
             missing  percent
hour               0      0.0
temperature        4     33.3
humidity           4     33.3
rainfall           4     33.3
observer           4     33.3
```

This little overview table (column, count, percent) is a good first look at the gaps in any dataset. Dividing the counts by `len(clean)`, the number of rows, gives the share of each column that is missing. A third of every measured column is missing here, so whatever we do next will matter.

**Why not `== np.nan`?** `NaN` means "unknown". Two unknown values are not known to be equal, so `NaN` is not equal to anything, **not even to another `NaN`**:

```python
print(np.nan == np.nan)
print((clean["temperature"] == np.nan).sum())
print(clean["temperature"].isna().sum())
```

```text
False
0
4
```

Comparing with `== np.nan` finds nothing. Always use `isna()`.

### Step 4 -- remove gaps with dropna
`dropna()` returns a new DataFrame without gaps. Its options decide **what** is removed:

- no options: drop every **row** that has a gap in **any** column;
- `subset=["col"]`: drop a row only if it has a gap in the listed column(s);
- `how="all"`: drop a row only if **all** its values are missing;
- `axis="columns"`: drop **columns** that contain a gap, instead of rows.

```python
print(len(clean), "rows before")
print(len(clean.dropna()), "rows after dropna()")
print(len(clean.dropna(subset=["humidity"])), "rows after dropna(subset=['humidity'])")
print(len(clean.dropna(how="all")), "rows after dropna(how='all')")
print(clean.dropna(axis="columns").columns.tolist(), "columns kept by dropna(axis='columns')")
```

```text
12 rows before
5 rows after dropna()
8 rows after dropna(subset=['humidity'])
12 rows after dropna(how='all')
['hour'] columns kept by dropna(axis='columns')
```

Plain `dropna()` threw away 7 of the 12 rows, although some of them (rows 7 and 8) had only one gap. `subset` is gentler: it looks only at the column you care about. `how="all"` dropped nothing, because the `hour` column is never empty. `axis="columns"` kept only `hour`, the one complete column. And `clean` itself still has 12 rows: each call returned a new table.

### Step 5 -- fill gaps with fillna
`fillna(value)` returns a new DataFrame or Series with every gap replaced by `value`. A **dictionary** gives a different value per column. The **median** (the middle value of the sorted numbers) is a common fill for measurements. `ffill()` (*forward fill*) copies the last known value downwards; it only makes sense when the rows are in time order.

```python
rain_filled = clean["rainfall"].fillna(0)
hum_median = clean["humidity"].median()
hum_filled = clean["humidity"].fillna(hum_median)
temp_ffill = clean["temperature"].ffill()

print(pd.DataFrame({"temperature": clean["temperature"], "ffill": temp_ffill,
                    "humidity": clean["humidity"], "median fill": hum_filled}))
print("humidity median used:", hum_median)

per_column = clean.fillna({"rainfall": 0, "observer": "unknown"})
print(per_column.isna().sum())
```

```text
    temperature  ffill  humidity  median fill
0          11.2   11.2      88.0         88.0
1          11.8   11.8      86.0         86.0
2           NaN   11.8      85.0         85.0
3          13.5   13.5       NaN         75.0
4          14.9   14.9      79.0         79.0
5           NaN   14.9       NaN         75.0
6           NaN   14.9       NaN         75.0
7          17.8   17.8      70.0         70.0
8           NaN   17.8      69.0         69.0
9          18.4   18.4       NaN         75.0
10         18.1   18.1      68.0         68.0
11         17.0   17.0      71.0         71.0
humidity median used: 75.0
hour           0
temperature    4
humidity       4
rainfall       0
observer       0
dtype: int64
```

Look at hours 11 and 12 (rows 5 and 6): forward fill copied 14.9 into both, although the day was warming quickly (17.8 an hour later). Forward fill is fine for one short gap, but it gets worse the longer the gap. The dictionary call filled only the two columns it named; temperature and humidity still have their 4 gaps each.

### Step 6 -- choose a strategy, then check what it changed

| Strategy | Use it when | Danger |
|---|---|---|
| leave as `NaN` | the summaries you need skip gaps (`mean`, `median`, `count` do) | some later tools refuse `NaN` |
| drop rows, `dropna(subset=...)` | few rows are affected, and those rows are useless without the value | you lose data; groups with many gaps shrink |
| fill a constant, `fillna(0)` | the gap really means that value (for example, you know "no entry" means 0 mm of rain) | 0 is a real value: it pulls the mean down |
| fill the median | a typical value is good enough, and the column has outliers | invents values; hides how many were missing |
| forward fill, `ffill()` | rows are in time order and values change slowly | wrong across long gaps, or across a change of station |

Whatever you choose, **compare before and after**: the row count, and the summary statistics you care about. Here is humidity, filled two ways:

```python
before = clean["humidity"]
after_zero = before.fillna(0)
after_median = before.fillna(before.median())
print(pd.DataFrame({
    "count": [before.count(), after_zero.count(), after_median.count()],
    "mean": [before.mean(), after_zero.mean(), after_median.mean()],
    "median": [before.median(), after_zero.median(), after_median.median()],
}, index=["before", "fill 0", "fill median"]).round(1))
```

```text
             count  mean  median
before           8  77.0    75.0
fill 0          12  51.3    69.5
fill median     12  76.3    75.0
```

`count()` counts the values that are not missing. Filling with 0 dragged the mean humidity from 77.0 down to 51.3, a value that never happened at this station. Filling with the median kept the median at 75.0 and moved the mean only a little. **Justify** your choice in one sentence, for example: "Humidity gaps are sensor faults, so I fill them with the median; the median stays 75.0."

### Step 7 -- a tool for the challenge: fill by group
Sometimes the best fill value depends on another column. Onion and potato prices are very different, so one median for both would be a poor fill. The recipe below gives **every row** the median of **its own group**. `groupby` is taught properly in M02-L04; for now, use it as a ready-made pattern:

```python
prices = pd.DataFrame({
    "crop": ["onion", "onion", "onion", "potato", "potato", "potato"],
    "price": [30.0, np.nan, 34.0, 18.0, 22.0, np.nan],
})
group_median = prices.groupby("crop")["price"].transform("median")
print(pd.DataFrame({"crop": prices["crop"], "price": prices["price"], "group median": group_median}))
prices["price"] = prices["price"].fillna(group_median)   # put the filled column back into the table
print(prices["price"].tolist())
```

```text
     crop  price  group median
0   onion   30.0          32.0
1   onion    NaN          32.0
2   onion   34.0          32.0
3  potato   18.0          20.0
4  potato   22.0          20.0
5  potato    NaN          20.0
[30.0, 32.0, 34.0, 18.0, 22.0, 20.0]
```

Read it as: "group the rows by `crop`, take the `price` column, and give each row the median of its group". `transform` keeps one value per row, so the result lines up with the table. `fillna` then accepts this Series: each gap gets the value from the same row. `table["column"] = ...` replaces that column with the new values (a new name would add a column).

## Exercises
Do these in the notebook (Colab or local Jupyter); this lesson needs pandas, so the in-browser runner is not available. Run the setup cells at the top first: they build `weather` and `survey`. Each exercise has a *Your turn* cell and a check cell. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell (or the setup cells) yet, or your cell stopped with an error before it finished. When your answer is right, the check prints `Correct!`. If you get confused, restart the notebook and run it again from the top: the setup cell rebuilds the original tables.

### Warm-up
**Find every gap in the weather table.** Station C's logger wrote `-999` when it failed. Replace every `-999` in `weather` with `NaN` and **assign the result back to `weather`**. Then store the number of missing values per column in `missing_per_col` (one count per column). The check tests that no `-999` is left and compares your counts with the true number of gaps.

### Practice
**Two cleaned copies.** Do the warm-up first: this exercise uses `weather` after `-999` has become `NaN`. Create:

- `dropped`: a copy of `weather` without the rows whose **temperature** is missing. Rows with gaps only in other columns must stay.
- `filled`: a copy of `weather` in which missing **rainfall** becomes 0 and missing **humidity** becomes the median humidity. Leave the temperature gaps as they are.

Do not change `weather` itself. The check compares row counts, counts the gaps that are left, and tests that the humidity median did not change.

### Challenge
**Clean the crop survey.** `survey` holds 60 farm plots with the columns `plot_id`, `district`, `crop` (rice, wheat or millet), `area_ha` and `yield_t_ha` (tonnes per hectare). Some yields are missing, and some district names are empty text `""`.

Write a function `clean_survey(df)` that does this, in this order, **without changing the `df` it receives**:

1. turn empty district names into missing values;
2. drop the plots that have no district;
3. fill each missing yield with the **median yield of the same crop**, computed on the plots that are left (Step 7 shows the pattern).

It returns two things: the cleaned DataFrame and a dictionary `report` with four keys: `"rows_before"` and `"rows_after"` (the number of rows of `df` and of the cleaned table) and `"yield_mean_before"` and `"yield_mean_after"` (the mean yield of `df`, gaps skipped, and of the cleaned table). Then call it: `cleaned, report = clean_survey(survey)`.

Before you write it, think: why is the median of the same crop a better fill here than one median for all plots?

<details><summary>Show answer to the "think" question</summary>

Because the crops have very different typical yields. In this survey the median yield is 1.70 t/ha for millet, 3.26 for wheat and 4.31 for rice, while the median of all plots is 3.32. One overall median would give a millet plot with a missing yield almost twice its typical value, and a rice plot too little.

</details>

## Common mistakes

### Believing that every missing value is NaN
**What happens:** a mean is far too low (station C's -51.5 degrees), or `isna().sum()` reports 0 gaps in a column full of `-999` or empty names. **Why:** sentinels such as `-999`, `-99` or sometimes `0`, and empty text `""`, are ordinary values to pandas. **Fix:** look at the data first (`head()`, `describe()`: a minimum of -999 is a warning sign), then convert each code to `NaN` with `replace()`, as in Step 3 (`demo.replace(-99.0, np.nan)`), and count again.

### Expecting `dropna()` to look only at the column you care about
**What happens:** `df.dropna()` removes far more rows than expected (7 of 12 in Step 4). **Why:** without options it drops a row if **any** column has a gap. **Fix:** say which columns matter, as with `clean.dropna(subset=["humidity"])` in Step 4. Compare `len()` before and after.

### Thinking `fillna` or `dropna` changes the table
**What happens:** you run `df.fillna(0)` or `df.dropna()`, and `df` still has its gaps. **Why:** these methods return a **new** table; the original is unchanged. **Fix:** assign the result: `df = df.fillna(0)`, or better, give it a new name such as `filled = df.fillna(...)`, so you can still compare before and after. Avoid `df["col"].fillna(0, inplace=True)`, which you will see in older tutorials: in pandas 2 it changes `df` with a warning, in pandas 3 it changes nothing (it only prints a `ChainedAssignmentError` warning). Write `df["col"] = df["col"].fillna(0)` instead (Step 7).

### Filling every gap with 0 (or the mean) by default
**What happens:** averages move (humidity 77.0 became 51.3 in Step 6), or a closed shop looks like a day with zero sales. **Why:** a fill value is an invented value. 0 is a real value, and the mean is pulled by outliers. **Fix:** first ask what the gap means. Leave it missing when the summary skips gaps anyway; fill 0 only when "missing" truly means zero; prefer the median for measurements with outliers; check before and after.

### Finding gaps with `== np.nan`
**What happens:** `(df["x"] == np.nan).sum()` gives 0 even when there are gaps. **Why:** `NaN` is not equal to anything, not even to itself. **Fix:** use `df["x"].isna()` to find gaps and `df["x"].notna()` to find values that are present.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
import numpy as np
import pandas as pd
print(pd.Series([1, np.nan, 3]).isna().sum())
```

<details><summary>Show answer</summary>

**Answer:** `1`

`isna()` gives `False, True, False`: only the middle value is missing. `sum()` counts the `True` values, so the answer is 1, the number of gaps (not 4, the sum of the values).

</details>

**Question 2.** A column `x` has 3 missing values. Why does `(df["x"] == np.nan).sum()` give 0?

- **A.** Because NaN is not equal to anything, not even to another NaN, so == with NaN always gives False
- **B.** Because pandas deletes missing values before comparing
- **C.** Because np.nan must be written as the text "nan"
- **D.** Because == only works on numbers, and NaN is text

<details><summary>Show answer</summary>

**Answer:** A. Because NaN is not equal to anything, not even to another NaN, so == with NaN always gives False

`NaN` means "unknown". Two unknown values are not known to be equal, so `np.nan == np.nan` is `False`: `==`, `<` and `>` with `NaN` always give `False` (only `!=` gives `True`). Nothing is deleted, and `NaN` is a special float value, not text. Use `df["x"].isna()` to find missing values.

</details>

**Question 3.** A table has 10 rows. One column has a missing value in 3 rows; all other columns are complete. What does `df.dropna()` (no options) return?

- **A.** The table with only the 3 empty cells removed; the rows keep their other values
- **B.** A table of 7 rows: each row with a gap is removed completely
- **C.** The table without that column
- **D.** The same 10 rows, because you did not give subset=

<details><summary>Show answer</summary>

**Answer:** B. A table of 7 rows: each row with a gap is removed completely

Without options, `dropna()` removes every **row** that has a gap in any column, so the 3 rows go and 7 remain. A table cannot have a hole removed from one cell. Removing columns needs `axis="columns"`. `subset=` limits which columns are looked at; without it, all columns are. And `df` itself stays unchanged unless you assign the result.

</details>

**Question 4.** A shop's daily sales sheet leaves the sales cell empty on days the shop was closed. You want the average sales on days the shop was open. What should you do with the empty cells?

- **A.** Fill them with 0, then take the mean
- **B.** Leave them missing (or drop those days), then take the mean
- **C.** Forward-fill them with the previous day's sales, then take the mean
- **D.** Fill them with the largest sales value, then take the mean

<details><summary>Show answer</summary>

**Answer:** B. Leave them missing (or drop those days), then take the mean

An empty cell here means "closed", not "zero sales on an open day". Leaving it as `NaN` works because `mean()` skips missing values, so only open days count; dropping those days gives the same result. Filling with 0 adds invented zero-sales days and pulls the average down. Forward fill and the largest value invent sales that never happened.

</details>

**Question 5.** A humidity column has the values 10, 11, 12 and 13, one faulty reading of 500, and two gaps. Which fill value keeps the two filled values typical of the column?

- **A.** The mean, 109.2
- **B.** The median, 12
- **C.** Both, because the mean and the median are the same here
- **D.** 0

<details><summary>Show answer</summary>

**Answer:** B. The median, 12

The mean is (10 + 11 + 12 + 13 + 500) / 5 = 109.2: the one faulty value drags it far above every normal reading. The median is the middle of the sorted values, 12, and one extreme value barely moves it. That is why the median is the safer fill when a column has outliers. 0 would be far below every real value.

</details>


## Go deeper
- [pandas user guide: Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) -- pandas development team; free public documentation, no account needed. The pandas code is published under the BSD-3-Clause licence; the documentation pages state no licence of their own, so we only link to them. The full reference for this lesson: which values count as missing, how calculations treat them, and every option of `dropna` and `fillna`. It describes pandas 3 and also covers `pd.NA`, a second missing-value marker that this lesson does not use; it is more detailed and more technical than this page.
- [How do I select a subset of a DataFrame?](https://pandas.pydata.org/docs/getting_started/intro_tutorials/03_subset_data.html) -- pandas development team; free public documentation, no account needed; link only, as above. A beginner tutorial on selecting columns, filtering rows with conditions (including `notna()`) and `.loc` / `.iloc`. It repeats M02-L02's selection tools and prepares M02-L04 (filtering and grouping).
