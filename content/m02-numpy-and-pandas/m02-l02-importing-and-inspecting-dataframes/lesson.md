---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M02-L02"
title: "Importing and inspecting DataFrames"
module: "M02"
objectives:
  - "You will be able to load a CSV file into a pandas DataFrame with pd.read_csv, including choosing the separator and parsing a date column."
  - "You will be able to inspect a DataFrame with shape, head, dtypes, info and describe, and state how many rows, columns and missing values it has."
  - "You will be able to select columns and rows by label and position (df[col], .loc, .iloc) and fix a column whose dtype was read wrongly."
duration_minutes: 75
difficulty: beginner
prerequisites: ["M02-L01", "M01-L07"]
outcomes: ["OUT-M02-02"]
context_example: {region: india, description: "A railway punctuality log: one row per train run with 7 columns: train number, route, departure date, arrival delay in minutes, distance in km, number of coaches and a weekend flag."}
resources: ["RES-PANDAS-INTRO-TABLES", "RES-PANDAS-INTRO-READ-WRITE", "RES-PANDAS-DOCS"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Importing and inspecting DataFrames

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m02-numpy-and-pandas/m02-l02-importing-and-inspecting-dataframes/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M02-L01 (NumPy arrays) and M01-L07 (files and errors).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser (not available for this lesson).** The in-browser Python runner is available for lessons that use only standard Python. This lesson needs libraries (NumPy and pandas), so use option 3 (Colab or local Jupyter).
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account; NumPy and pandas are already installed there), or download it and run it in Jupyter on your own computer (needs Python, NumPy and pandas: `pip install numpy pandas`). It runs on any CPU in a few seconds. It writes five small CSV files into a temporary folder and deletes them in its last cell; it downloads nothing.

Reading works on a phone, but wide tables need sideways scrolling. Running the notebook is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to load a CSV file into a pandas DataFrame with pd.read_csv, including choosing the separator and parsing a date column.
2. You will be able to inspect a DataFrame with shape, head, dtypes, info and describe, and state how many rows, columns and missing values it has.
3. You will be able to select columns and rows by label and position (df[col], .loc, .iloc) and fix a column whose dtype was read wrongly.

## Why it matters
A railway operator sends you a file of 200 train runs. Each line is one run: train number, route, departure date, arrival delay in minutes, distance, number of coaches, and whether it ran at the weekend. Your manager asks: "Which routes are late most often?"

Before you can answer, you must know what is **actually** in the file. Did every column load? Are the dates real dates, or just text? Are some delays missing, or written as a word such as `cancelled`? A wrong answer often starts with a file that was read wrongly and never checked. This lesson teaches the first five minutes of every data project: load the file, inspect it, and pick out the parts you need. Everything later in this course, including machine learning, starts from a table loaded this way.

*All files in this lesson are synthetic: the notebook invents them with fixed seeds. Train numbers, routes, delays and the other values are illustrative, not real railway, bike-share or weather data.*

## Intuition first
**pandas** is a free Python library for tables. Its main object is the **DataFrame**: a table with **named columns** and a **label for every row**, called the **index**.

Think of a DataFrame as several NumPy arrays (M02-L01) standing side by side. Each column is one labelled array, called a **Series**. All columns share the same row labels, so row 3 of `route` and row 3 of `arrival_delay_min` belong to the same train run. Each column has its own **dtype**: one column can hold whole numbers, the next one text, the next one dates.

![A DataFrame drawn as four columns standing side by side, each labelled as a Series with its own dtype, all sharing one index column of row labels 0, 1, 2, 3 on the left.](dataframe-columns.svg)

**Text description of the diagram.** On the left is a narrow column headed "index" with the row labels 0, 1, 2 and 3. To its right stand four columns, each in its own box: `train_no` (dtype int64), `route` (text), `departure_date` (datetime) and `arrival_delay_min` (float64). Under each box is the word "Series". A bracket over all four boxes says "DataFrame = Series that share one index". A dashed line goes across row 3 through all the columns to show that the values in one row belong together.

There are two ways to point at a row:

- by its **label** (the index value), with `.loc`;
- by its **position** (first, second, ...), with `.iloc`, as in a list or a NumPy array.

With the default index 0, 1, 2, ... the labels and the positions look the same, but they behave differently at the end of a slice, as you will see in Step 4.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed with pandas 3.1. Where pandas 2.2 prints something different, the text says so.

### Step 0 -- the files
The first code cell of the notebook writes five small CSV files into a temporary folder, `folder`, which is a `pathlib.Path`. A **CSV file** (comma-separated values) is a plain text file: one row per line, with the values separated by a comma (or by another character, as you will see). The worked example uses `railway_sample.csv`, 40 runs from March. The exercises use the other files.

```python
import pandas as pd
```

`pd` is the usual short name for pandas, as `np` is for NumPy. `folder / "railway_sample.csv"` builds the path of a file inside the folder.

### Step 1 -- read a CSV file
`pd.read_csv(path)` reads a CSV file and returns a DataFrame. `head()` shows the first 5 rows.

```python
sample = pd.read_csv(folder / "railway_sample.csv")
sample.head()
```

```text
   train_no        route departure_date arrival_delay_min  distance_km  \
0     90110  Mumbai-Pune     2025-03-25                13          192   
1     90180   Delhi-Agra     2025-03-23                18          233   
2     90122   Delhi-Agra     2025-03-22                31          233   
3     90125   Delhi-Agra     2025-03-13                10          233   
4     90188  Mumbai-Pune     2025-03-06                 3          192   

   coaches  is_weekend  
0       17       False  
1       17        True  
2       15        True  
3       20       False  
4       17       False  
```

This is the plain-text version. In a notebook you see a formatted table. The table is too wide for the line, so pandas prints the last two columns underneath; the `\` at the end of the first header line means "continued below". The numbers 0 to 4 on the left are the **index**: pandas gave each row a label, starting at 0. A notebook shows the value of a cell's **last line**, so `sample.head()` needs no `print()`.

### Step 2 -- what did we actually load?
```python
print(sample.shape)
print(sample.dtypes)
```

```text
(40, 7)
train_no             int64
route                  str
departure_date         str
arrival_delay_min      str
distance_km          int64
coaches              int64
is_weekend            bool
dtype: object
```

`shape` is (rows, columns), as for a NumPy array: 40 runs, 7 columns. `dtypes` shows each column's type. (The last line, `dtype: object`, describes the list of types itself; ignore it.) Two surprises:

- `departure_date` is **text**, not a date. `read_csv` does not turn text into dates unless you ask.
- `arrival_delay_min` is **text** too, although delays are numbers. Two runs say `cancelled`, and one word that is not a number makes the whole column text.

**pandas versions.** pandas 3 shows text columns as `str`. pandas 2 shows them as `object`. Both mean "text" here, so do not be surprised if your notebook prints `object`.

`info()` prints one line per column: its position (`#`), its name, how many values are **not missing** (*non-null*), and its dtype.

```python
sample.info()
```

```text
<class 'pandas.DataFrame'>
RangeIndex: 40 entries, 0 to 39
Data columns (total 7 columns):
 #   Column             Non-Null Count  Dtype
---  ------             --------------  -----
 0   train_no           40 non-null     int64
 1   route              40 non-null     str  
 2   departure_date     40 non-null     str  
 3   arrival_delay_min  40 non-null     str  
 4   distance_km        40 non-null     int64
 5   coaches            40 non-null     int64
 6   is_weekend         40 non-null     bool 
dtypes: bool(1), int64(3), str(3)
memory usage: 2.0 KB
```

`RangeIndex: 40 entries, 0 to 39` means the row labels are 0 to 39. Every column has 40 non-null values, so nothing is marked as missing yet: the word `cancelled` is a value, not a gap. (pandas 2 writes the first line as `<class 'pandas.core.frame.DataFrame'>`, shows `object` instead of `str`, and the memory line slightly differently.) `info()` **prints** its report; it does not give back a value you can store.

`describe()` summarises the **numeric** columns only:

```python
sample.describe()
```

```text
           train_no  distance_km    coaches
count     40.000000    40.000000  40.000000
mean   90149.800000   294.575000  18.325000
std       29.553255   119.259228   3.407289
min    90103.000000   192.000000  12.000000
25%    90124.750000   192.000000  16.750000
50%    90142.500000   233.000000  18.000000
75%    90180.750000   362.000000  21.000000
max    90199.000000   532.000000  24.000000
```

`count` is the number of non-missing values, `std` the standard deviation (how spread out the values are; M03 explains it), and `25%`, `50%`, `75%` are quartiles (`50%` is the median). Two things to notice. `arrival_delay_min` is **missing** from this summary, because it is text. And the "mean train number" 90149.8 is a number without meaning: `train_no` is a label stored as digits. `describe()` cannot know that; you must.

### Step 3 -- fix the types while reading
`parse_dates=[...]` turns the named columns into dates. `na_values=[...]` lists extra words that mean "missing". pandas marks a missing value as `NaN` ("not a number").

```python
sample = pd.read_csv(folder / "railway_sample.csv", parse_dates=["departure_date"], na_values=["cancelled"])
print(sample.dtypes)
print(sample.isna().sum())
```

```text
train_no                      int64
route                           str
departure_date       datetime64[us]
arrival_delay_min           float64
distance_km                   int64
coaches                       int64
is_weekend                     bool
dtype: object
train_no             0
route                0
departure_date       0
arrival_delay_min    2
distance_km          0
coaches              0
is_weekend           0
dtype: int64
```

`departure_date` is now a date-and-time type, `datetime64`. (Here pandas 3 prints `datetime64[us]` and pandas 2 `datetime64[ns]`: the part in brackets is only the precision, and it can differ between files and versions.) `arrival_delay_min` is now `float64`: pandas uses decimal numbers because `NaN` is a special float value. `isna()` marks every missing value with `True`; `.sum()` then counts the `True` values **per column**, like `mask.sum()` in M02-L01. So this table has 2 missing delays.

pandas already treats some markers as missing without being told: an empty cell, `NA`, `n/a`, `NaN`, `null` and a few more. Words such as `cancelled` or `no data` are not on that list, so you must name them.

You can also fix a column **after** reading. `pd.to_numeric(column, errors="coerce")` turns every value that is not a number into `NaN` (*coerce* means "force"):

```python
raw = pd.read_csv(folder / "railway_sample.csv")
delays = pd.to_numeric(raw["arrival_delay_min"], errors="coerce")
print(delays.dtype, delays.isna().sum())
print(round(sample["arrival_delay_min"].mean(), 1), "minutes mean delay (cancelled runs left out)")
```

```text
float64 2
17.4 minutes mean delay (cancelled runs left out)
```

Assigning to `raw["column"]` replaces that column in the table with the new values; the next lessons use this often.

```python
raw["arrival_delay_min"] = pd.to_numeric(raw["arrival_delay_min"], errors="coerce")   # replace the text column
print(raw["arrival_delay_min"].dtype)
```

```text
float64
```

`mean()` skips missing values, so the mean is taken over the 38 runs that have a delay. (Whether a cancelled train *should* be left out is a question about meaning, not about code. M02-L03 is about exactly that.)

### Step 4 -- select columns and rows
- `df["col"]` gives one column, as a **Series**.
- `df[["a", "b"]]` gives a smaller DataFrame. Note the **two** pairs of brackets: the inner pair is a Python list of names.
- `df.loc[rows, columns]` selects by **label**. A label slice **includes** its end: `0:3` means labels 0, 1, 2 **and 3**.
- `df.iloc[rows, columns]` selects by **position**, like NumPy. A position slice **excludes** its end: `0:3` means positions 0, 1, 2.

```python
print(type(sample["route"]))
print(sample[["train_no", "route"]].shape)
print(sample.loc[0:3, ["route", "coaches"]])
print(sample.iloc[0:3, 0:2])
```

```text
<class 'pandas.Series'>
(40, 2)
         route  coaches
0  Mumbai-Pune       17
1   Delhi-Agra       17
2   Delhi-Agra       15
3   Delhi-Agra       20
   train_no        route
0     90110  Mumbai-Pune
1     90180   Delhi-Agra
2     90122   Delhi-Agra
```

`.loc[0:3, ...]` gave **4** rows (labels 0 to 3), `.iloc[0:3, ...]` gave **3** rows (positions 0 to 2). With `.loc` you name columns; with `.iloc` you count them (`0:2` is the first two columns). (pandas 2 prints the type as `<class 'pandas.core.series.Series'>`.)

A boolean mask (M02-L01) works inside `.loc` too: it keeps the rows where the mask is `True`, together with the columns you list.

```python
late = sample["arrival_delay_min"] > 40
sample.loc[late, ["train_no", "departure_date", "arrival_delay_min"]]
```

```text
    train_no departure_date  arrival_delay_min
14     90138     2025-03-18               61.0
24     90135     2025-03-24               44.0
39     90173     2025-03-09               49.0
```

The index labels 14, 24 and 39 stay with their rows, so you can always find a row again in the full table. A comparison with `NaN` gives `False`, so the two cancelled runs are not in the result.

### Step 5 -- when reading goes wrong: the separator
Some files use `;` between values. This is common in exports from countries where `,` is the decimal mark (as in `3,5` for three and a half). Here is a small station file read with the default comma:

```python
wrong = pd.read_csv(folder / "stations.csv")
print(wrong.shape)
print(wrong.columns.tolist())
right = pd.read_csv(folder / "stations.csv", sep=";")
print(right.shape)
right
```

```text
(4, 1)
['station;state;platforms']
(4, 3)
           station          state  platforms
0       Agra Cantt  Uttar Pradesh          6
1    Pune Junction    Maharashtra          6
2   Patna Junction          Bihar         10
3  Chennai Central     Tamil Nadu         17
```

Read with the wrong separator, the file has **one** column whose name is the whole header line. There is no error message, so only `shape` or `head()` tells you. `sep=";"` fixes it.

**The habit to keep:** after every `read_csv`, look at `shape`, `head()` and `dtypes` (or `info()`) before you analyse anything.

| Problem you see | Likely cause | Fix |
|---|---|---|
| `shape` shows 1 column | wrong separator | `sep=";"` (or the right character) |
| a date column has dtype `str` / `object` | dates are not parsed by default | `parse_dates=["col"]` |
| a number column has dtype `str` / `object` | a word such as `cancelled` in it | `na_values=["word"]` or `pd.to_numeric(col, errors="coerce")` |

Files can also differ in their *encoding* (how letters are stored as bytes); a file that is not UTF-8 may show strange characters or an error. This lesson does not practise that; `read_csv` has an `encoding=` option for it.

## Exercises
Do these in the notebook (Colab or local Jupyter); this lesson needs pandas, so the in-browser runner is not available. Run the setup cells at the top first: they import pandas and write the files into `folder`. Each exercise has a *Your turn* cell and a check cell. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell (or the setup cells) yet, or your cell stopped with an error before it finished. When your answer is right, the check prints `Correct!`.

### Warm-up
**Read the full railway log.** The file `folder / "railway_log.csv"` holds the April runs, with the same 7 columns as the sample. Read it into `trains` so that `departure_date` is a date column. Then store the number of rows in `n_rows` and the number of columns in `n_cols`, taken from `trains.shape` (do not type the numbers). The check tests the dtype of `departure_date` and compares your two numbers with the file.

### Practice
**The bike-share export.** `folder / "bike_trips.csv"` is a city bike-share export with 5 columns: `trip_id`, `start_station`, `start_time`, `duration_min` and `member_type`. It uses **semicolons** between values, and some values are missing. Create:

- `bikes`: the file read correctly (5 columns);
- `n_missing`: the **total** number of missing values in the whole table (one number);
- `mean_duration`: the mean of `duration_min` (pandas skips missing values when it computes a mean).

Use pandas to compute the numbers; do not count by eye.

### Challenge
**Wet days in the weather file.** `folder / "weather_daily.csv"` has 60 days of a weather station with the columns `date`, `temp_c` and `rain_mm`. A few `rain_mm` readings say `no data`, so pandas reads the column as text.

1. Read the file into `weather`, and make `weather["rain_mm"]` a numeric column in which every `no data` becomes a missing value (`NaN`). Do **not** turn them into 0: an unknown amount of rain is not "no rain". Keep all 60 days.
2. Build `wet_days` with `.loc`: only the `date` and `rain_mm` columns (in that order), of the rows where `rain_mm` is **greater than** 10.

Think about the order of the two steps: can you compare text with the number 10?

## Common mistakes

### Trusting `read_csv` to guess everything
**What happens:** a semicolon file loads as one column, or a date column stays text, and the analysis gives nonsense or an error much later. **Why:** `read_csv` splits at commas and does not parse dates unless you say so. It rarely complains. **Fix:** after reading, check `shape`, `head()` and `dtypes`. Then use `sep=";"` or `parse_dates=["col"]` as needed.

### Forgetting that `.loc` includes the end and `.iloc` does not
**What happens:** `df.loc[0:5]` returns 6 rows and `df.iloc[0:5]` returns 5, and a calculation is off by one row. **Why:** `.loc` works with labels, and "from label 0 to label 5" includes 5. `.iloc` works with positions, like Python slices. **Fix:** use `.iloc` when you mean "the first five rows"; use `.loc` when you mean "the rows with these labels" or a boolean mask. Check the result with `len()`.

### Writing `df.shape()` or storing `df.info()`
**What happens:** `df.shape()` stops with `TypeError: 'tuple' object is not callable`, and `summary = df.info()` makes `summary` equal to `None`. **Why:** `shape` is a stored tuple, not a method (no brackets). `info()` is a method that prints its report and gives back nothing. **Fix:** write `df.shape`; read `info()` on the screen, and use values such as `df.isna().sum()` when you need numbers in code.

### Reading `describe()` as a summary of every column
**What happens:** a column that you expected is not in the `describe()` table, or a "mean" such as the mean train number looks important. **Why:** by default `describe()` covers numeric columns only, and it cannot tell a measurement from a number used as a label. **Fix:** if a column is missing from `describe()`, check its dtype: it may have been read as text. Ignore statistics of ID columns.

### Expecting a number column with one word in it to be numeric
**What happens:** a delay or rainfall column has dtype `str` (pandas 3) or `object` (pandas 2), `describe()` skips it, and `df["rain_mm"] > 10` stops with a `TypeError`. **Why:** one value that is not a number, such as `cancelled` or `no data`, makes the whole column text. **Fix:** name the word with `na_values=[...]` when reading, or convert with `pd.to_numeric(col, errors="coerce")`, then check `isna().sum()` to see how many values became missing.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A DataFrame `df` has 100 rows and the default index 0, 1, 2, ... How many rows do `df.loc[0:5]` and `df.iloc[0:5]` return?

- **A.** 6 and 5
- **B.** 5 and 5
- **C.** 5 and 6
- **D.** 6 and 6

<details><summary>Show answer</summary>

**Answer:** A. 6 and 5

`.loc` selects by label, and a label slice includes its end: labels 0, 1, 2, 3, 4 and 5 are 6 rows. `.iloc` selects by position, like a list or NumPy slice, and stops before the end: positions 0 to 4 are 5 rows. With the default index, labels and positions look the same, which is exactly why this difference is easy to miss.

</details>

**Question 2.** A file uses `;` between its values. What does `pd.read_csv(path)` with no other options give?

- **A.** An error message, because the file is not a CSV file
- **B.** A DataFrame with one column; each line stays in one piece, semicolons included
- **C.** A correct table, because pandas finds the separator by itself
- **D.** An empty DataFrame

<details><summary>Show answer</summary>

**Answer:** B. A DataFrame with one column; each line stays in one piece, semicolons included

By default `read_csv` splits each line at commas only. There are no commas, so it reads every line as one long value, in one column (the column name is the whole header line, such as `'station;state;platforms'`). It does not stop with an error, which is why `shape` and `head()` are worth checking. The fix is `pd.read_csv(path, sep=";")`.

</details>

**Question 3.** What does this code print?

```python
import pandas as pd
df = pd.DataFrame({"city": ["Pune", "Agra", "Patna"], "platforms": [6, 6, 10]})
print(df.shape)
```

<details><summary>Show answer</summary>

**Answer:** `(3, 2)`

`shape` is (rows, columns). The table has 3 rows (one per city) and 2 columns (`city` and `platforms`). `shape` has no brackets after it: it is a stored fact, not a method, so `df.shape()` would stop with a `TypeError`.

</details>

**Question 4.** Which call shows, for every column, how many values are not missing and what its dtype is?

- **A.** `df.info()`
- **B.** `df.describe()`
- **C.** `df.head()`
- **D.** `df.shape`

<details><summary>Show answer</summary>

**Answer:** A. `df.info()`

`info()` prints one line per column with its non-null count and dtype (it prints; it does not return a table). `describe()` gives statistics such as mean and quartiles, by default only for the numeric columns. `head()` shows the first rows, and `shape` only the numbers of rows and columns.

</details>

**Question 5.** A CSV column contains the values `12`, `7` and `no data`. After `pd.read_csv` with default options, what is the column's dtype, and how do you fix it?

- **A.** float64, with no data read as NaN; nothing to fix
- **B.** Text (str in pandas 3, object in pandas 2); fix it with na_values=["no data"] or pd.to_numeric(..., errors="coerce")
- **C.** int64; the text value is dropped automatically
- **D.** Text; fix it with astype(float)

<details><summary>Show answer</summary>

**Answer:** B. Text (str in pandas 3, object in pandas 2); fix it with na_values=["no data"] or pd.to_numeric(..., errors="coerce")

One value that is not a number makes the whole column text. pandas already treats a few markers such as an empty cell, `NA` or `n/a` as missing, but `no data` is not one of them. `na_values=["no data"]` while reading, or `pd.to_numeric(column, errors="coerce")` afterwards, turns it into `NaN`, and the column becomes `float64`. `astype(float)` stops with a `ValueError`, because the text `no data` cannot become a number.

</details>


## Go deeper
- [What kind of data does pandas handle?](https://pandas.pydata.org/docs/getting_started/intro_tutorials/01_table_oriented.html) -- pandas development team; free public documentation, no account needed. The pandas code is published under the BSD-3-Clause licence; the documentation pages state no licence of their own, so we only link to them. A short tutorial page on the DataFrame and the Series, with pictures that match the Intuition section of this lesson.
- [How do I read and write tabular data?](https://pandas.pydata.org/docs/getting_started/intro_tutorials/02_read_write.html) -- pandas development team; free public documentation, no account needed; link only, as above. The next tutorial page: `read_csv`, `head`, `dtypes` and `info` on a different example table, plus writing files and reading spreadsheets (not covered here). Its example reads a file from the pandas website; our notebook needs no download.
- [pandas: Getting started](https://pandas.pydata.org/docs/getting_started/index.html) -- pandas development team; free public documentation, no account needed; link only, as above. The start page of the official guide, with installation help and the list of all the short tutorials. Use it to find the next topics (selecting subsets, which M02-L03 and M02-L04 use).
