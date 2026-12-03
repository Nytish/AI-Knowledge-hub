---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M02-L04"
title: "Filtering and grouping"
module: "M02"
objectives:
  - "You will be able to filter DataFrame rows with boolean conditions combined by &, | and ~, and with isin and between."
  - "You will be able to group rows with groupby and compute one or several aggregates (sum, mean, count, size) per group, including named aggregation with agg."
  - "You will be able to answer a business question by chaining filter, groupby, aggregate and sort_values, and return a tidy result table."
duration_minutes: 80
difficulty: beginner
prerequisites: ["M02-L03"]
outcomes: ["OUT-M02-04"]
context_example: {region: global, description: "Sales transactions from a small chain of grocery shops in four cities (for example Pune, Nairobi, Lima and Manila): date, city, store, product category, units and unit price."}
resources: ["RES-PANDAS-INTRO-SUBSET", "RES-PANDAS-GROUPBY"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Filtering and grouping

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m02-numpy-and-pandas/m02-l04-filtering-and-grouping/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read). Prerequisites: M02-L03 (cleaning missing values), which builds on M02-L01 (NumPy arrays and boolean masks) and M02-L02 (DataFrames).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces (for errors, the last line of the message). The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser Python runner is available for lessons that use only standard Python. This lesson needs libraries (NumPy and pandas), so use option 3 (Colab or local Jupyter).
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account; NumPy and pandas are already installed there), or download it and run it in Jupyter on your own computer (needs Python, NumPy and pandas: `pip install numpy pandas`). It runs on any CPU in a few seconds and downloads nothing.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to filter DataFrame rows with boolean conditions combined by &, | and ~, and with isin and between.
2. You will be able to group rows with groupby and compute one or several aggregates (sum, mean, count, size) per group, including named aggregation with agg.
3. You will be able to answer a business question by chaining filter, groupby, aggregate and sort_values, and return a tidy result table.

## Why it matters
A small chain of grocery shops has two shops in each of four cities: Pune, Nairobi, Lima and Manila. Every sale is one row: the date, the city, the shop, the product category (fruit, vegetables, dairy, bakery, drinks), the number of units and the price per unit. After one year there are 1 000 rows. (In this lesson the data is invented. The city names are only labels; the numbers say nothing about real shops.)

The manager asks: *"Which city sold the most vegetables in March?"* You cannot read that off 1 000 rows. You need two skills. **Filtering** keeps only the rows you need (vegetables, March). **Grouping** puts the remaining rows into groups (one per city) and summarises each group with one number (the total). Almost every everyday data question, in business, public health or science, is some mix of these two. In machine learning you use them to explore data, to find problems in it, and to build features, such as "average spend per customer".

## Intuition first
**Filtering** is like holding a list of yes/no answers next to the table. For each row you ask a question, such as "is the city Lima?". The answers form a column of `True` and `False`: a **mask**. You keep the rows marked `True`. You already did this with NumPy arrays in M02-L01; a pandas mask works the same way, one answer per row.

**Grouping** follows three steps, often called **split-apply-combine**:

1. **Split** the rows into groups, one group per value of a column (one per city).
2. **Apply** a calculation to each group, such as a sum or a count.
3. **Combine** the results into one small table: one row per group.

![Three panels. The table: six rows of city and units. Split by city: Lima (2, 5), Manila (3), Pune (4, missing, 6). Apply sum and combine: Lima 7, Manila 3, Pune 10; the missing value is skipped and the city names become the index.](split-apply-combine.svg)

**Text description of the diagram.** Panel 1 is a table with six rows of city and units: Pune 4, Lima 2, Pune missing (NaN), Lima 5, Pune 6, Manila 3. An arrow leads to panel 2, "Split by city": the rows are sorted into three groups. Lima has 2 and 5. Manila has 3. Pune has 4, missing and 6. An arrow leads to panel 3, "Apply sum, combine": each group is added up, and the results form one small table: Lima 7, Manila 3, Pune 10. A note says the missing value is skipped by the sum and the city names become the index (the row labels) of the result. Steps 5 and 6 of the worked example print these same three tables.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed (pandas 3.1.1; with pandas 2.x a few type names and error messages in the output look slightly different).

### Step 0 -- the data
The first cell of the notebook builds two invented tables with a fixed seed, so everyone gets the same numbers: `sales` (1 000 transactions) and `mandi_prices` (240 crop prices from mandis, which are wholesale markets, in three Indian states). You do not need to understand every line of it. One detail: the `month` column is the month number of `date` (1 = January), added so you can filter by month without date tools.

```text
pandas 3.1.1
sales: (1000, 7)  mandi_prices: (240, 5)
```

### Step 1 -- look at the data
Before filtering or grouping, check what one row means. Here one row is one transaction: one category bought in one shop on one day.

```python
print(sales.head())
print()
print(mandi_prices.head(3))
```

```text
        date     city      store    category  units  unit_price  month
0 2025-01-01     Pune     Pune-1       dairy      6        2.16      1
1 2025-01-02     Lima     Lima-1  vegetables      5        1.75      1
2 2025-01-03   Manila   Manila-1      bakery      4        1.98      1
3 2025-01-05     Lima     Lima-1      drinks      3        2.16      1
4 2025-01-05  Nairobi  Nairobi-2       fruit      2        0.73      1

         state  mandi    crop  month  price
0  Maharashtra  MAH-1  tomato      3  26.79
1  Maharashtra  MAH-1  tomato      4  24.70
2  Maharashtra  MAH-1  tomato      5  29.01
```

**New columns.** Assigning to a new column name adds a column to a DataFrame. Arithmetic on columns works row by row, as with NumPy arrays in M02-L01. Here we try it on a small copy (`.copy()`, M02-L01), so `sales` itself stays unchanged:

```python
demo = sales.head(3).copy()                 # a small copy of the first 3 rows
demo["units_x10"] = demo["units"] * 10      # a new column: one value per row
print(demo[["units", "units_x10"]])
```

```text
   units  units_x10
0      6         60
1      5         50
2      4         40
```

Why `.copy()`? In pandas 2, adding a column to a part of a table (such as `head(3)` or a filtered table) can print a `SettingWithCopyWarning`, and changing values in some parts can even change the original table. pandas 3 never changes the original through a part; this is different from NumPy views in M02-L01. Taking a `.copy()` is clear in both versions.

### Step 2 -- one condition gives a mask
A comparison on a column, such as `sales["units"] >= 8`, gives a **boolean mask**: a Series of `True` and `False`, one per row. `sales[mask]` keeps the rows where the mask is `True`. `mask.sum()` counts the `True` values, because `True` counts as 1 and `False` as 0.

```python
big = sales["units"] >= 8
print(big.head())
print("rows with at least 8 units:", big.sum())
print(sales[big].head(3))
```

```text
0    False
1    False
2    False
3    False
4    False
Name: units, dtype: bool
rows with at least 8 units: 106
         date     city      store category  units  unit_price  month
5  2025-01-05  Nairobi  Nairobi-2   drinks      8        2.28      1
7  2025-01-06  Nairobi  Nairobi-1    dairy      8        3.68      1
16 2025-01-08     Pune     Pune-1    fruit      8        2.27      1
```

Notice that the kept rows keep their original index labels (5, 7, 16). Filtering never renumbers rows.

### Step 3 -- combine conditions with &, | and ~
- `&` means *and*: both conditions must be true.
- `|` means *or*: at least one condition must be true.
- `~` means *not*: it turns `True` into `False` and the other way round.

Put **brackets around each condition**. Python applies `&` and `|` before comparisons such as `==` and `>=`, so without brackets it tries to combine the wrong pieces and stops with an error.

```python
lima_dairy = sales[(sales["city"] == "Lima") & (sales["category"] == "dairy")]
bakery_or_drinks = sales[(sales["category"] == "bakery") | (sales["category"] == "drinks")]
not_fruit = sales[~(sales["category"] == "fruit")]
print("Lima and dairy:  ", len(lima_dairy))
print("bakery or drinks:", len(bakery_or_drinks))
print("not fruit:       ", len(not_fruit))
```

```text
Lima and dairy:   50
bakery or drinks: 394
not fruit:        808
```

Python's own words `and`, `or` and `not` do not work here. They need **one** `True` or `False`, and a Series contains many. The notebook catches the error with `try`/`except` (M01-L07), so it keeps running:

```python
try:
    sales[(sales["city"] == "Lima") and (sales["category"] == "dairy")]
except ValueError as error:
    print("ValueError:", error)
```

```text
ValueError: The truth value of a Series is ambiguous. Use a.empty, a.item(), a.any() or a.all().
```

(pandas 2.2 words the list slightly differently: `Use a.empty, a.bool(), a.item(), a.any() or a.all().`) *Ambiguous* means "it is not clear what you mean": should the whole Series count as true when *any* value is true, or only when *all* are? Pandas refuses to guess. Use `&`, `|` and `~` instead.

### Step 4 -- shortcuts: isin and between
- `column.isin([...])` is `True` where the value is one of the listed values. It replaces a chain of `|`.
- `column.between(low, high)` is `True` where `low <= value <= high`. **Both ends are included** by default.

```python
snacks = sales["category"].isin(["bakery", "drinks"])
mid_price = sales["unit_price"].between(1.00, 2.00)   # 1.00 <= price <= 2.00
spring = sales["month"].between(3, 5)                 # March, April, May
print("bakery or drinks:", snacks.sum())
print("price 1.00 to 2.00:", mid_price.sum())
print("all three at once:", (snacks & mid_price & spring).sum())
```

```text
bakery or drinks: 394
price 1.00 to 2.00: 440
all three at once: 41
```

The first count, 394, equals the `|` version in Step 3: `isin` is a shorter way to write the same filter. Masks can be stored in variables and combined later, as in the last line.

### Step 5 -- grouping: split
A tiny table makes the three steps visible. `None` becomes `NaN` (missing, M02-L03), so one Pune value is missing.

```python
tiny = pd.DataFrame({
    "city": ["Pune", "Lima", "Pune", "Lima", "Pune", "Manila"],
    "units": [4, 2, None, 5, 6, 3],
})
print(tiny)

grouped = tiny.groupby("city")
print(grouped)        # not a table yet: a GroupBy object waiting for a calculation
for city, group in grouped:
    print(city, "->", group["units"].tolist())
```

```text
     city  units
0    Pune    4.0
1    Lima    2.0
2    Pune    NaN
3    Lima    5.0
4    Pune    6.0
5  Manila    3.0
<pandas.api.typing.DataFrameGroupBy object at 0x7f18f2dc9940>
Lima -> [2.0, 5.0]
Manila -> [3.0]
Pune -> [4.0, nan, 6.0]
```

`tiny.groupby("city")` only prepares the groups: this is the *split*. Printing it shows a GroupBy object, not a table, because nothing has been calculated yet. (The number after `at` is a memory address; it changes every time. With pandas 2.x the name reads `pandas.core.groupby.generic.DataFrameGroupBy`.) The `for` loop shows what is inside each group. By default, groups come in sorted order of their labels.

### Step 6 -- apply and combine: sum, mean, size, count
An **aggregate** turns many values into one, such as a sum or a mean. Asking a GroupBy object for an aggregate does the *apply* and *combine* steps.

```python
print(grouped["units"].sum())
print(grouped["units"].mean())
print(grouped.size())
print(grouped["units"].count())
```

```text
city
Lima       7.0
Manila     3.0
Pune      10.0
Name: units, dtype: float64
city
Lima      3.5
Manila    3.0
Pune      5.0
Name: units, dtype: float64
city
Lima      2
Manila    1
Pune      3
dtype: int64
city
Lima      2
Manila    1
Pune      2
Name: units, dtype: int64
```

The four results, from top to bottom:

- `sum()` adds the units in each group. It skips the missing value: Pune is 4 + 6 = 10.
- `mean()` also skips it: Pune's mean is (4 + 6) / 2 = 5.0, not 10 / 3.
- `size()` counts **rows** in each group, missing values included: Pune has 3 rows.
- `count()` counts **non-missing values** in the column: Pune has only 2 known values.

**Named aggregation** computes several aggregates at once and gives each result column a name. The pattern inside `agg` is `new_name=("column", "function")`:

```python
summary = grouped.agg(
    total=("units", "sum"),
    rows=("units", "size"),
    known=("units", "count"),
)
print(summary)
```

```text
        total  rows  known
city                      
Lima      7.0     2      2
Manila    3.0     1      1
Pune     10.0     3      2
```

This is exactly panel 3 of the diagram, with two extra columns.

### Step 7 -- the grouped column becomes the index
After grouping, the group labels become the **index** of the result (the row labels on the left), not an ordinary column. `reset_index()` turns the index back into a column. `as_index=False` inside `groupby` does the same in one go.

```python
units_by_category = sales.groupby("category")["units"].sum()
print(units_by_category)
print()
print(units_by_category.reset_index())
print()
print(sales.groupby("category", as_index=False)["units"].sum().columns.tolist())
```

```text
category
bakery        1082
dairy          964
drinks         949
fruit          945
vegetables    1048
Name: units, dtype: int64

     category  units
0      bakery   1082
1       dairy    964
2      drinks    949
3       fruit    945
4  vegetables   1048

['category', 'units']
```

In the first result, `category` is printed above the labels: it is the *name of the index*, not a column. After `reset_index()` it is a normal column and the rows are numbered 0 to 4. A table with ordinary columns and one row per item is often called **tidy**; it is easy to save, merge or plot.

### Step 8 -- named aggregation on the real table
One row per category, with three named result columns. `.round(2)` only makes the printout shorter.

```python
by_category = sales.groupby("category").agg(
    total_units=("units", "sum"),
    mean_price=("unit_price", "mean"),
    n_rows=("units", "size"),
)
print(by_category.round(2))
```

```text
            total_units  mean_price  n_rows
category                                   
bakery             1082        2.05     206
dairy               964        2.43     198
drinks              949        1.45     188
fruit               945        1.83     192
vegetables         1048        1.17     216
```

### Step 9 -- chain the steps to answer a question
Back to the manager's question: **which city sold the most vegetable units in March?** Filter (vegetables, March), group by city, aggregate (sum of units), sort (largest first). `sort_values(ascending=False)` puts the largest value first. The outer brackets allow one step per line, which is easier to read and to check.

```python
veg_march = (
    sales[(sales["category"] == "vegetables") & (sales["month"] == 3)]
    .groupby("city")["units"]
    .sum()
    .sort_values(ascending=False)
)
print(veg_march)
```

```text
city
Lima       34
Nairobi    30
Manila     17
Pune       13
Name: units, dtype: int64
```

Read the answer from the first row: **Lima** sold the most vegetable units in March (34). On a DataFrame with several columns, `sort_values` also needs the column name: `sort_values("column", ascending=False)`.

### Step 10 -- filter before or after grouping?
The order of the steps changes the question you answer.

- *"Average units of large orders (8 or more), per city."* The condition is about **rows**, so filter **before** grouping.
- *"Stores whose average order is above 5 units."* The condition is about a **group result**, so aggregate first and filter the result **after**.

```python
large_avg = sales[sales["units"] >= 8].groupby("city")["units"].mean()
print(large_avg.round(2))
print()
store_avg = sales.groupby("store")["units"].mean()
print(store_avg[store_avg > 5].round(2))
```

```text
city
Lima       9.09
Manila     9.08
Nairobi    8.76
Pune       8.55
Name: units, dtype: float64

store
Manila-1     5.09
Manila-2     5.06
Nairobi-1    5.23
Pune-2       5.26
Name: units, dtype: float64
```

The first result has one row per city (all four cities have large orders). The second keeps only the four stores whose average is above 5; a filter on a Series works just like a filter on a DataFrame.

## Exercises
Do these in the notebook (option 3): this lesson needs pandas, so the exercises do not run in the in-browser runner. Each exercise has a starter cell and a check cell. Replace every `...` with your code, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: run the setup cell (the first code cell) and your own cell first. When your answer is right, the check prints `Correct!`.

### Warm-up
**Big orders in two cities.** Create `big_orders`: the rows of `sales` where the city is **Pune or Nairobi** and the order has **at least 5 units**. Use `isin` for the cities and `&` to combine the two conditions (Steps 3 and 4). The check tests that only these two cities are left, that no order has fewer than 5 units, and the number of rows.

### Practice
**Revenue per city.**

1. Add a column `revenue` to `sales`: units times unit price, for every row.
2. Create `by_city`: one row per city with two named columns, `total_revenue` (the sum of `revenue`) and `n_orders` (the number of rows), sorted so that the city with the **largest** total revenue comes first.

Keep the city as the index (do not reset it). The check tests the column names and their order, the totals, the sorting, and that all 1 000 orders are counted. Before you run the check, predict: will the city with the most orders also have the most revenue? Then look at `n_orders` in your `by_city` to find out.

### Challenge
**The monsoon tomato question.** Use `mandi_prices` (columns `state`, `mandi`, `crop`, `month`, `price`). Answer this question: **"In June to September, which state had the highest average tomato price, and by how much did it exceed the state with the lowest average?"**

Store the answer as a tuple `answer = (state, gap)`. `state` is the name of the state (text). `gap` is the highest state average minus the lowest state average, rounded to 2 decimals. Use the data; do not type the numbers. Decide first: which filters do you need *before* grouping, and which values do you read from the sorted result? The check also recognises some typical filter mistakes and tells you which one it sees.

## Common mistakes

### Using `and` instead of `&`
**What happens:** `sales[sales["city"] == "Pune" and sales["units"] > 5]` stops with `ValueError: The truth value of a Series is ambiguous ...`. **Why:** `and`, `or` and `not` need one `True`/`False`, but a comparison on a column gives a whole Series. **Fix:** use `&`, `|` and `~`, with brackets around each condition: `sales[(sales["city"] == "Pune") & (sales["units"] > 5)]`. Forgetting the brackets gives a different error (a `TypeError` or a wrong filter), because `&` is applied before `==`.

### Expecting `groupby` to return a table
**What happens:** `print(sales.groupby("city"))` shows something like `<... DataFrameGroupBy object at 0x...>` instead of numbers. **Why:** `groupby` only *splits*; it waits until you say what to calculate. **Fix:** add an aggregate: `.sum()`, `.mean()`, `.size()`, `.count()` or `.agg(...)`.

### Confusing `count` with `size`
**What happens:** "number of orders" comes out too small for some groups. **Why:** `count()` counts only non-missing values in a column; `size()` counts rows. They differ whenever a column has missing values (Pune in Step 6: size 3, count 2). **Fix:** use `size()` (or `("any_column", "size")` inside `agg`) to count rows, and `count()` when you really want "how many known values".

### Looking for the grouped column among the columns
**What happens:** after `result = sales.groupby("category")["units"].sum()`, `result["category"]` stops with a `KeyError`. **Why:** the grouped column became the **index** of the result. **Fix:** use the index (`result.index`, or `result.loc["dairy"]`), or turn it back into a column with `result.reset_index()` or `groupby(..., as_index=False)`.

### Filtering at the wrong moment
**What happens:** you get an answer, but to a different question. **Why:** a filter *before* grouping removes rows ("average of large orders"); a filter *after* aggregating removes groups ("cities whose average is large"). **Fix:** ask whether the condition is about single rows or about a group result, then put the filter before or after `groupby` (Step 10).

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A table `buses` has one row per bus trip, with columns `hour` (0-23) and `late_min` (minutes late). Which line correctly keeps the morning trips (hour below 10) that were more than 5 minutes late?

- **A.** `buses[buses["hour"] < 10 and buses["late_min"] > 5]`
- **B.** `buses[(buses["hour"] < 10) & (buses["late_min"] > 5)]`
- **C.** `buses[buses["hour"] < 10 & buses["late_min"] > 5]`
- **D.** `buses[(buses["hour"] < 10) and (buses["late_min"] > 5)]`

<details><summary>Show answer</summary>

**Answer:** B. `buses[(buses["hour"] < 10) & (buses["late_min"] > 5)]`

Combine row conditions with `&` and put brackets around each condition. Python's `and` needs a single True or False, so it fails on a Series with a ValueError (options A and D). Without brackets (option C), Python works out `10 & buses["late_min"]` first, because `&` comes before `<` and `>`, and the filter fails or means something else.

</details>

**Question 2.** What does this code print?

```python
import pandas as pd
trips = pd.DataFrame({"route": ["A", "B", "A", "A"], "late_min": [3, 0, 7, 2]})
print(trips.groupby("route").size())
```

<details><summary>Show answer</summary>

**Answer:** 

```text
route
A    3
B    1
dtype: int64
```

`size()` counts the rows in each group: route A has 3 trips and route B has 1. The group labels (A, B) become the index, and the index name `route` is printed above them. The values of `late_min` do not matter for `size()`.

</details>

**Question 3.** The Pune group has 3 rows, and one of them has a missing (NaN) value in `units`. What do `groupby("city").size()` and `groupby("city")["units"].count()` give for Pune?

- **A.** 3 and 3
- **B.** 2 and 3
- **C.** 3 and 2
- **D.** 2 and 2

<details><summary>Show answer</summary>

**Answer:** C. 3 and 2

`size()` counts rows, missing or not, so it gives 3. `count()` counts the non-missing values in the column, so it gives 2. Use `size()` for "how many orders" and `count()` for "how many known values".

</details>

**Question 4.** You want the product category with the highest revenue in March. In which order should the steps go?

- **A.** group by category, sort, keep March, sum revenue
- **B.** keep March rows, group by category, sum revenue, sort largest first
- **C.** sum revenue, keep March rows, group by category, sort largest first
- **D.** sort largest first, group by category, keep March rows, sum revenue

<details><summary>Show answer</summary>

**Answer:** B. keep March rows, group by category, sum revenue, sort largest first

The condition "in March" is about rows, so filter first. Then split into categories, aggregate each group (sum of revenue), and sort the small result so the top category is in the first row. Summing before grouping would give one number for the whole table, and sorting before aggregating does not order the totals.

</details>

**Question 5.** After `result = sales.groupby("city")["units"].sum()`, where are the city names?

- **A.** In a column called `city` next to `units`
- **B.** In the index (the row labels) of `result`; `result.reset_index()` turns them into a column
- **C.** They are lost; only the sums are kept
- **D.** In the column names of `result`

<details><summary>Show answer</summary>

**Answer:** B. In the index (the row labels) of `result`; `result.reset_index()` turns them into a column

The grouped column becomes the index of the result, one label per group. That is why `result["city"]` fails with a KeyError. Use `reset_index()` (or `as_index=False` in `groupby`) when you need `city` as an ordinary column, for example before merging or saving a tidy table.

</details>


## Go deeper
- [pandas getting started tutorials: How do I select a subset of a DataFrame?](https://pandas.pydata.org/docs/getting_started/intro_tutorials/03_subset_data.html) -- pandas development team; free public documentation, no account needed. The page states no licence itself; the pandas source repository is BSD-3-Clause, so we only link to it. A short beginner tutorial: selecting columns, filtering rows with conditions, `isin`, and `loc`/`iloc`. Good for a second explanation of Steps 2 to 4.
- [pandas user guide: Group by: split-apply-combine](https://pandas.pydata.org/docs/user_guide/groupby.html) -- pandas development team; free public documentation, same licence situation. A long reference page. Read the introduction and the "Aggregation" section (including named aggregation); the later sections (transformation, filtration, apply) go beyond this lesson.
