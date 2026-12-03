---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M02-L01"
title: "NumPy arrays and vectorization"
module: "M02"
objectives:
  - "You will be able to create NumPy arrays from lists and with np.arange, np.zeros and a seeded random generator, and report their shape, ndim and dtype."
  - "You will be able to select values from 1-D and 2-D arrays with indexing, slicing and boolean masks."
  - "You will be able to replace a Python loop with a vectorized expression (element-wise arithmetic, broadcasting and aggregation along an axis) and confirm that both give the same result."
duration_minutes: 80
difficulty: beginner
prerequisites: ["M01-L08", "M00-L03"]
outcomes: ["OUT-M02-01"]
context_example: {region: global, description: "Daily maximum temperatures for 5 cities over 14 days, stored as a 5 x 14 array: convert all of them from Celsius to Fahrenheit in one line, find each city's hottest day, and flag days above 35 degrees."}
resources: ["RES-NUMPY-DOCS", "RES-NUMPY-BROADCASTING", "RES-NUMPY-INDEXING"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# NumPy arrays and vectorization

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m02-numpy-and-pandas/m02-l01-numpy-arrays-and-vectorization/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read). Prerequisites: M01-L08 (modules and imports) and M00-L03 (vectors and matrices).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz with answers is near the end of this page.
2. **Run the exercises in your browser (not available for this lesson).** The in-browser Python runner is available for lessons that use only standard Python. This lesson needs libraries (NumPy), so use option 3 (Colab or local Jupyter).
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account; NumPy is already installed there), or download it and run it in Jupyter on your own computer (needs Python and NumPy: `pip install numpy`). It runs on any CPU in a few seconds and downloads nothing.

Reading works on a phone. Running the notebook is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to create NumPy arrays from lists and with np.arange, np.zeros and a seeded random generator, and report their shape, ndim and dtype.
2. You will be able to select values from 1-D and 2-D arrays with indexing, slicing and boolean masks.
3. You will be able to replace a Python loop with a vectorized expression (element-wise arithmetic, broadcasting and aggregation along an axis) and confirm that both give the same result.

## Why it matters
A weather service keeps the daily maximum temperature for 5 cities over 14 days: 70 numbers. It wants three things: every value in degrees Fahrenheit for an American partner, each city's hottest day, and a flag on every day above 35 degrees Celsius (a heat warning).

With what you know from M01, each task is a loop inside a loop. That works, but it is long, easy to get wrong, and slow when 70 numbers become 70 million. **NumPy** is a free Python library for tables of numbers. With NumPy each task is **one line** that works on the whole table at once. pandas, the library in the next lessons, is built on NumPy, and almost every machine-learning library expects NumPy arrays. This lesson gives you the three basic skills: make an array, pick parts of it, and compute on all of it without a loop.

*All numbers in this lesson are synthetic: invented by the notebook with a fixed seed. They are illustrative, not real weather or market data.*

## Intuition first
In M00-L03 you met a **matrix**: numbers arranged in rows and columns, with a **shape** written rows x columns. A NumPy **array** is the same idea in Python. It is a grid of numbers, and **all values have the same type** (all decimal numbers, for example). A list can hold anything; an array holds values of one type (here, numbers), and that is what makes it fast.

Our temperature table has 5 rows (one per city) and 14 columns (one per day). NumPy writes its shape as the tuple `(5, 14)`: rows first.

Many NumPy operations can work in one direction of the table. Each direction has a number, called an **axis**:

- **`axis=0` goes down the rows.** It combines the 5 cities, so you get one result **per day** (14 values).
- **`axis=1` goes across the columns.** It combines the 14 days, so you get one result **per city** (5 values).

![A grid of 5 rows (cities Lisbon, Nairobi, Jaipur, Oslo, Cairo) and 14 columns (days 1 to 14). A solid arrow pointing down is labelled axis=0, one result per day; a dashed arrow pointing right is labelled axis=1, one result per city.](array-axes.svg)

**Text description of the diagram.** A grid with 5 rows and 14 columns. The rows are the cities Lisbon, Nairobi, Jaipur, Oslo and Cairo, at row positions 0 to 4. The columns are days 1 to 14, at column positions 0 to 13. The title says shape (5, 14) = 5 rows x 14 columns. A solid arrow pointing down beside the grid is labelled "axis=0: down the rows, one result per day (14 values)". A dashed arrow pointing right below the grid is labelled "axis=1: across the columns, one result per city (5 values)". The Jaipur row (row 2) is shaded grey to show that positions start at 0.

The same table, printed small with labels (only days 1 to 3 shown):

```text
             day 1   day 2   day 3   ...
row 0 Lisbon  24.9    20.9    26.3   ...
row 1 Nairobi 26.4    22.4    26.1   ...
row 2 Jaipur  38.2    38.3    43.4   ...
row 3 Oslo    19.0    21.7    21.4   ...
row 4 Cairo   32.2    37.5    30.4   ...
```

A memory trick: the axis you name is the direction that **disappears**. `axis=1` removes the 14 columns and keeps the 5 rows.

The second big idea is **vectorization**: you write the calculation once for the whole array, and NumPy applies it to every value. `temps * 9 / 5 + 32` converts all 70 temperatures. You never write the loop; NumPy runs it for you, inside fast compiled code.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed (Python 3.13, NumPy 2.5).

### Step 0 -- import NumPy and make the data
Everyone imports NumPy with the short name `np` (you saw `import ... as ...` in M01-L08). Then the notebook makes the table with a **seeded random generator**. `np.random.default_rng(42)` creates a generator with the seed 42. Its numbers look random, but the same seed **always** gives the same numbers, on every computer. That is why your results match this page.

```python
import numpy as np

cities = ["Lisbon", "Nairobi", "Jaipur", "Oslo", "Cairo"]
city_means = np.array([24.0, 25.0, 37.0, 21.0, 33.0])   # invented typical maxima

rng = np.random.default_rng(42)
temps = rng.normal(loc=city_means[:, None], scale=3, size=(5, 14)).round(1)
```

`rng.normal(...)` draws numbers that are usually close to `loc` (here, each city's typical temperature) and spread by about `scale` (3 degrees). `size=(5, 14)` asks for 5 rows and 14 columns, and `.round(1)` keeps one decimal. Step 6 explains `city_means[:, None]`. The notebook makes a second table in the same cell, `mandi_prices`, for the challenge.

### Step 1 -- the hook: a loop versus one line
Convert all 70 temperatures from Celsius to Fahrenheit (multiply by 9/5, then add 32). First the M01 way, with two loops; then the NumPy way. (`temps.tolist()` turns the array into ordinary Python lists, so the loop uses only M01 tools.)

```python
fahrenheit_loop = []
for row in temps.tolist():      # one row per city, as a plain Python list
    new_row = []
    for t in row:               # one value per day
        new_row.append(t * 9 / 5 + 32)
    fahrenheit_loop.append(new_row)

fahrenheit = temps * 9 / 5 + 32  # the whole table at once

print(fahrenheit_loop[0][:3])
print(fahrenheit[0][:3])
```

```text
[76.82, 69.62, 79.34]
[76.82 69.62 79.34]
```

The same numbers, from one line instead of six. The list prints with commas; a NumPy array prints without them.

### Step 2 -- create arrays and inspect them
Here are three ways to make an array, and the three facts to ask every array for:

```python
readings = np.array([24.5, 26.0, 31.2])   # from a Python list
days = np.arange(1, 15)                    # 1, 2, ..., 14 (the end, 15, is not included)
empty = np.zeros((5, 14))                  # 5 rows, 14 columns, all 0.0

print(readings)
print(days)
print("shape:", readings.shape, days.shape, empty.shape)
print("ndim: ", readings.ndim, days.ndim, empty.ndim)
print("dtype:", readings.dtype, days.dtype, empty.dtype)
```

```text
[24.5 26.  31.2]
[ 1  2  3  4  5  6  7  8  9 10 11 12 13 14]
shape: (3,) (14,) (5, 14)
ndim:  1 1 2
dtype: float64 int64 float64
```

- `np.arange(start, stop)` works like `range()`: it stops **before** `stop`.
- `shape` is the size in each direction, as a tuple. `(3,)` means 3 values in one direction (the comma shows it is a tuple). `(5, 14)` means 5 rows and 14 columns.
- `ndim` is the number of directions (*dimensions*): 1 for a single row of values (a *1-D* array), 2 for a table (a *2-D* array).
- `dtype` (data type) is the type of **every** value: `float64` is a decimal number, `int64` a whole number. With older NumPy versions (before 2.0) on Windows you may see `int32` instead of `int64`; both are whole numbers. NumPy prints `26.0` as `26.` to save space.
- `shape`, `ndim` and `dtype` have no brackets after them: they are facts stored with the array, not functions you call.

**List or array?** `*` means something different for each:

```python
print([20, 30] * 2)            # a list: repeated
print(np.array([20, 30]) * 2)  # an array: every value doubled
```

```text
[20, 30, 20, 30]
[40 60]
```

### Step 3 -- the temperature table and the seed
Print the table with a city name in front of each row:

```python
print("shape:", temps.shape, "| ndim:", temps.ndim, "| dtype:", temps.dtype)
for i in range(5):
    print(cities[i], temps[i])
```

```text
shape: (5, 14) | ndim: 2 | dtype: float64
Lisbon [24.9 20.9 26.3 26.8 18.1 20.1 24.4 23.1 23.9 21.4 26.6 26.3 24.2 27.4]
Nairobi [26.4 22.4 26.1 22.1 27.6 24.9 24.4 23.  28.7 24.5 23.7 23.9 26.6 26.1]
Jaipur [38.2 38.3 43.4 35.8 35.5 34.6 38.8 40.4 36.7 34.5 34.5 39.  39.2 38.6]
Oslo [19.  21.7 21.4 21.7 23.6 21.7 23.  21.2 21.9 22.9 16.6 20.  19.6 19.1]
Cairo [32.2 37.5 30.4 35.9 28.  32.  33.5 34.8 35.1 35.4 32.  31.6 35.6 32.4]
```

Each **row** is one city; each **column** is one day. A new generator with the **same seed** repeats the same numbers:

```python
again = np.random.default_rng(42).normal(loc=city_means[:, None], scale=3, size=(5, 14)).round(1)
print(again[0][:4])
print(temps[0][:4])
```

```text
[24.9 20.9 26.3 26.8]
[24.9 20.9 26.3 26.8]
```

"Random" here means "looks random", not "different every time". A different seed gives different numbers; the same seed gives the same numbers, which is what makes the exercise checks possible.

### Step 4 -- indexing and slicing
In a 2-D array, `temps[row, column]` picks one value. Counting starts at 0, as with lists. A slice `start:stop` stops **before** `stop`. A `:` on its own means "all", and a missing start or stop means "from the beginning" or "to the end". Negative numbers count from the end, as with lists.

```python
print(temps[0, 0])      # Lisbon (row 0), day 1 (column 0)
print(temps[1])         # all 14 days for Nairobi (row 1)
print(temps[:, 0])      # day 1 for all 5 cities (column 0)
print(temps[3, :7])     # Oslo, days 1 to 7 (columns 0 to 6)
print(temps[4, 10:])    # Cairo, days 11 to 14 (column 10 to the end)
print(temps[0, -1])     # Lisbon, last day (negative numbers count from the end)
```

```text
24.9
[26.4 22.4 26.1 22.1 27.6 24.9 24.4 23.  28.7 24.5 23.7 23.9 26.6 26.1]
[24.9 26.4 38.2 19.  32.2]
[19.  21.7 21.4 21.7 23.6 21.7 23. ]
[32.  31.6 35.6 32.4]
27.4
```

One number gives one value; a slice gives a smaller array. `temps[1]` (one row) and `temps[:, 0]` (one column) are both 1-D arrays.

### Step 5 -- boolean masks
A comparison on an array compares **every value** and gives an array of `True`/`False` values of the same shape. Such an array is called a **boolean mask**. Putting a mask inside `[ ]` keeps only the values where the mask is `True`. `sum()` on a mask counts the `True` values (`True` counts as 1, `False` as 0).

```python
cold = temps < 20
print(cold[3])                 # Oslo: which days were below 20?
print(cold.dtype, cold.shape)
print(cold.sum())              # how many cold days in the whole table
print(temps[cold])             # the cold temperatures themselves
```

```text
[ True False False False False False False False False False  True False
  True  True]
bool (5, 14)
5
[18.1 19.  16.6 19.6 19.1]
```

(NumPy wrapped Oslo's 14 values over two lines.) To combine two conditions, use `&` (and) or `|` (or), and put **brackets around each comparison**:

```python
mild = (temps >= 25) & (temps <= 30)
print(mild.sum(), "days between 25 and 30 degrees")
extreme = (temps < 18) | (temps > 42)
print(temps[extreme])
```

```text
12 days between 25 and 30 degrees
[43.4 16.6]
```

Python's own `and` does not work here. `temps[(temps >= 25) and (temps <= 30)]` stops with an error. Python prints several lines; the last line is the important one:

```text
ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
```

*Ambiguous* means "it could mean more than one thing". Python's `and` needs **one** `True` or `False`, but a mask holds many. In the notebook this line is a comment, so the notebook still runs; remove the `#` to see the error yourself.

**Views versus copies.** A slice of an array is a **view**: it shows part of the *same* numbers, not a separate copy. So changing the slice changes the original. `.copy()` makes an independent copy. We experiment on a copy of the table, so `temps` itself stays unchanged:

```python
scratch = temps.copy()          # a separate table to experiment on

first_days = scratch[0, :3]     # a view
first_days[0] = 99.9
print(scratch[0, :3])           # the table changed too

safe = scratch[1, :3].copy()    # a real copy
safe[0] = 99.9
print(scratch[1, :3])           # the table did not change
```

```text
[99.9 20.9 26.3]
[26.4 22.4 26.1]
```

This is different from Python lists: a slice of a list is a copy.

### Step 6 -- vectorization: arithmetic, broadcasting and axes
**Element-wise arithmetic.** `temps * 9 / 5 + 32` in Step 1 worked value by value (*element-wise*). Two arrays of the **same shape** also combine value by value: the first with the first, the second with the second, and so on.

**Broadcasting.** Suppose each city's thermometer reads a known amount too high or too low. The corrections form a column of shape `(5, 1)`: 5 rows, 1 column, one number per city. When you subtract it from the `(5, 14)` table, NumPy *stretches* (broadcasts) the single column across all 14 days, so each row gets its own correction.

```python
corrections = np.array([[0.5], [-0.3], [1.0], [0.0], [-0.8]])
print(corrections.shape)
corrected = temps - corrections
print(temps[2, :3], "->", corrected[2, :3])    # Jaipur: 1.0 subtracted
print(temps[1, :3], "->", corrected[1, :3])    # Nairobi: 0.3 added
```

```text
(5, 1)
[38.2 38.3 43.4] -> [37.2 37.3 42.4]
[26.4 22.4 26.1] -> [26.7 22.7 26.4]
```

`city_means[:, None]` in Step 0 did the same thing: `None` adds a new direction of length 1, so the shape `(5,)` becomes `(5, 1)`, and each city's typical temperature is stretched across its 14 days. This lesson uses only this simplest case (a `(5, 1)` column with a `(5, 14)` table, or a single number with any array). The full broadcasting rules are linked in Go deeper.

**Aggregation along an axis.** *Aggregation* means combining many values into one, such as a mean. `mean`, `max`, `min`, `sum` and `argmax` (the *position* of the largest value) can work along one axis. Remember: `axis=1` gives one result **per city**, `axis=0` one result **per day**.

```python
print("mean per city:", temps.mean(axis=1).round(1))
print("max per city: ", temps.max(axis=1))
hottest_day = temps.argmax(axis=1) + 1          # +1: positions start at 0, days at 1
for i in range(5):
    print(cities[i], "was hottest on day", hottest_day[i])
print("mean per day: ", temps.mean(axis=0).round(1))
print(temps.mean(axis=0).shape, temps.mean(axis=1).shape)
```

```text
mean per city: [23.9 25.  37.7 21.  33.3]
max per city:  [27.4 28.7 43.4 23.6 37.5]
Lisbon was hottest on day 14
Nairobi was hottest on day 9
Jaipur was hottest on day 3
Oslo was hottest on day 5
Cairo was hottest on day 2
mean per day:  [28.1 28.2 29.5 28.5 26.6 26.7 28.8 28.5 29.3 27.7 26.7 28.2 29.  28.7]
(14,) (5,)
```

Without `axis`, `temps.mean()` combines all 70 values into one number.

**Comparing neighbours, and checking against a loop.** `temps[:, 1:]` is days 2 to 14 and `temps[:, :-1]` is days 1 to 13. Placed on top of each other, each value of the first sits above the value of the **day before**. So their difference is the change from one day to the next, with shape `(5, 13)`. Below, we count for each city the days that were more than 4 degrees warmer than the day before. Then we compute the same counts with a loop and compare. `np.array_equal(a, b)` checks that two arrays are exactly equal. `np.allclose(a, b)` checks that they are equal up to tiny float rounding, which is the safe test for decimal results.

```python
change = temps[:, 1:] - temps[:, :-1]
warm_jumps = (change > 4).sum(axis=1)
print(change.shape, warm_jumps)

loop_jumps = []
for c in range(5):
    count = 0
    for d in range(1, 14):
        if temps[c, d] - temps[c, d - 1] > 4:
            count = count + 1
    loop_jumps.append(count)
print(loop_jumps)
print(np.array_equal(warm_jumps, loop_jumps))
print(np.allclose(fahrenheit, fahrenheit_loop))  # Step 1's two results
```

```text
(5, 13) [3 2 3 0 2]
[3, 2, 3, 0, 2]
True
True
```

This is the habit to keep: when you replace a loop with a vectorized expression, **compare the two results once** before you trust the short version.

### Step 7 -- how much faster? (illustration only)
Vectorized code is not only shorter. The notebook converts 100,000 random temperatures both ways and times them with `time.perf_counter()` (a stopwatch from the standard library). The loop uses a *list comprehension*, the one-line loop you saw as a preview in M01-L05. One run on our computer printed:

```text
same result: True
the vectorized line was about 28 times faster on this computer
```

Your number will be different: timings change from run to run and from computer to computer. That is why nothing checks this number. Only the first line, `same result: True`, will always be the same.

## Exercises
Do these in the notebook (Colab or local Jupyter); this lesson needs NumPy, so the in-browser runner is not available. Each exercise has a *Your turn* cell and a check cell. Replace every `...` with your answer, run your cell, then run the check cell below it. Run the setup cells at the top of the notebook first, because the exercises use `np`, `temps` and `mandi_prices`.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell (or the setup cells) yet, or your cell stopped with an error before it finished. When your answer is right, the check prints `Correct!`.

### Warm-up
**Revenue per item.** A small shop sells six items. Their prices are `2.5, 4.0, 1.25, 10.0, 3.75, 0.5` and the quantities sold are `1, 2, 3, 4, 5, 6`. Create:

- `prices`: a NumPy array of the six prices, made from a list;
- `quantities`: a NumPy array of the quantities, made with `np.arange` (think about where it stops);
- `revenue`: the revenue of each item (price times quantity), with **one** multiplication and no loop;
- `n_dims`: the number of dimensions of `revenue`, read from the array (not typed).

Then print `revenue.shape`, `revenue.ndim` and `revenue.dtype` and look at them. The check tests the type, shape and dtype of each array, then the values and `n_dims`.

### Practice
**Jaipur's hot week.** Use the `temps` table. Jaipur is row 2. Create:

- `last_week`: Jaipur's temperatures for the **last 7 days** (days 8 to 14), made with **one slice**;
- `hot_days`: a boolean mask of `last_week` that is `True` where the temperature is above 35;
- `hot_values`: only the temperatures of `last_week` that are above 35, selected with the mask.

Use the variables; do not type the temperatures yourself.

### Challenge
**Vectorize the onion-price report.** `mandi_prices` holds weekly onion prices (rupees per kg) for 4 wholesale markets (rows) over 12 weeks (columns). A colleague wrote `loop_version(prices)` (it is in the notebook) with two nested loops. It returns three results:

1. `per_quintal`: every price converted from rupees per kg to rupees per quintal (1 quintal = 100 kg);
2. `market_means`: the mean price **per market** in rupees per quintal (one number per row);
3. `big_rises`: **per market**, how many weeks the price rose by **more than 10 percent** compared with the week before.

Write `vectorized_version(prices)` that returns the same three results **without any loop** (no `for`, no `while`, no comprehension) and without calling `loop_version`. It must work for any 2-D price table, not only `mandi_prices`: the check also tests a second, smaller table. Before you write a line, decide: which axis gives one result per market? Which two slices put "this week" next to "the week before"? Then compare your results with `loop_version(mandi_prices)` yourself with `np.allclose` before running the check.

## Common mistakes

### Using `*` on a list and expecting maths
**What happens:** `[20, 30] * 2` gives `[20, 30, 20, 30]`, not `[40, 60]`. **Why:** for a Python list, `*` means "repeat the list". **Fix:** turn the list into an array first: `np.array([20, 30]) * 2` gives `[40 60]`. If a result has twice as many values as you expected, check `type(...)`: it may still be a list.

### Mixing up rows, columns and the axis
**What happens:** `temps.mean(axis=0)` gives 14 values when you wanted one mean per city. **Why:** shape `(5, 14)` is rows first, and `axis=0` goes *down* the rows, combining the cities. **Fix:** say it aloud: "the axis I name disappears". For one result per city you must remove the 14 days, which are along `axis=1`. Then check the result's `.shape`: `(5,)` per city, `(14,)` per day.

### Using `and` / `or`, or forgetting the brackets
**What happens:** `temps[(temps > 30) and (temps < 35)]` stops with `ValueError: The truth value of an array with more than one element is ambiguous`, and `temps[temps > 30 & temps < 35]` also stops with an error. **Why:** `and` and `or` need one `True`/`False`; and without brackets Python works out `30 & temps` first. **Fix:** use `&` (and), `|` (or), and put brackets around every comparison: `(temps > 30) & (temps < 35)`.

### Thinking a slice is a copy
**What happens:** you change a slice, and the original array changes too. **Why:** an array slice is a view of the same numbers (to save memory and time). A list slice, in contrast, is a copy. **Fix:** when you want to change part of an array without touching the original, use `.copy()`: `part = temps[3, :7].copy()`.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What is the shape of `np.zeros((3, 4)).sum(axis=0)`?

- **A.** `(3,)`
- **B.** `(4,)`
- **C.** `(3, 4)`
- **D.** `()`

<details><summary>Show answer</summary>

**Answer:** B. `(4,)`

`np.zeros((3, 4))` has 3 rows and 4 columns. `axis=0` adds down the rows, so the 3 rows are combined and one total is left for each of the 4 columns: shape `(4,)`. `(3,)` would be `axis=1`, one total per row. `(3, 4)` would keep every value. `()` is the shape of a single number, which is what `sum()` gives with no axis at all.

</details>

**Question 2.** What does this code print?

```python
import numpy as np
print(np.array([1, 2, 3]) * 2)
print([1, 2, 3] * 2)
```

<details><summary>Show answer</summary>

**Answer:**

```text
[2 4 6]
[1, 2, 3, 1, 2, 3]
```

On a NumPy array, `* 2` multiplies every value (element-wise), and NumPy prints arrays without commas. On a Python list, `* 2` repeats the list, so you get six values. This is why vectorized maths needs an array, not a list.

</details>

**Question 3.** `temps` is a NumPy array of temperatures. Which expression selects the values that are above 30 and below 35?

- **A.** `temps[temps > 30 and temps < 35]`
- **B.** `temps[(temps > 30) & (temps < 35)]`
- **C.** `temps[temps > 30 & temps < 35]`
- **D.** `temps[(temps > 30) | (temps < 35)]`

<details><summary>Show answer</summary>

**Answer:** B. `temps[(temps > 30) & (temps < 35)]`

Each comparison makes a True/False array, and `&` combines two such arrays value by value. Python's `and` works only on single True/False values, so the first option stops with a ValueError. Without brackets, `&` is applied before the comparisons (`30 & temps` is worked out first), which also fails. `|` means 'or': every temperature is either above 30 or below 35, so the last option selects everything.

</details>

**Question 4.** What does this code print?

```python
import numpy as np
a = np.arange(5)
b = a[1:3]
b[0] = 99
print(a)
```

<details><summary>Show answer</summary>

**Answer:** `[ 0 99  2  3  4]`

A slice of a NumPy array is a view: `b` shows part of the same numbers as `a`, it is not a separate copy. Changing `b[0]` therefore changes `a[1]`. (NumPy adds spaces so the numbers line up.) Use `a[1:3].copy()` if you need an independent copy. Python lists behave differently: a list slice is a copy.

</details>

**Question 5.** What is the dtype of `np.array([1, 2.5, 3])`?

- **A.** int64
- **B.** float64
- **C.** a mix: int64 for 1 and 3, float64 for 2.5
- **D.** object

<details><summary>Show answer</summary>

**Answer:** B. float64

An array holds values of one type only. Because `2.5` needs a decimal point, NumPy converts all three values to decimal numbers, `float64` (64-bit floats), and stores `1.0`, `2.5`, `3.0`. A mix of types inside one array is not possible. `object` is used for general Python objects (for example a mix that includes `None`), not for ordinary numbers.

</details>


## Go deeper
- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) -- NumPy Developers; free public documentation, no account needed. The NumPy project publishes its code under the BSD-3-Clause licence; the licence statement does not mention the documentation, so we only link to it. A long beginner guide. Its sections on array attributes, creating arrays, indexing and slicing, and basic array operations repeat Steps 2 to 6 with other examples. It also covers topics this lesson skips, such as reshaping and sorting.
- [NumPy user guide: Indexing on ndarrays](https://numpy.org/doc/stable/user/basics.indexing.html) -- NumPy Developers; free public documentation, no account needed; link only, as above. The full reference for Steps 4 and 5. It goes much deeper than this lesson: read "Basic indexing" (slices and views) and the boolean-array part of "Advanced indexing", and skip the rest for now.
- [NumPy user guide: Broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html) -- NumPy Developers; free public documentation, no account needed; link only, as above. The general rules behind Step 6: when two arrays of different shapes can be combined, and when NumPy refuses. It uses more mathematical language than this lesson.
