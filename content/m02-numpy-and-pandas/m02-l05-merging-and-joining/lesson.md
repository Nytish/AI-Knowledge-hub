---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M02-L05"
title: "Merging and joining"
module: "M02"
objectives:
  - "You will be able to combine two DataFrames on a key column with pd.merge and predict the number of rows produced by inner, left, right and outer joins."
  - "You will be able to detect join problems (unmatched keys, duplicate keys, different key names or dtypes) using indicator=True, validate= and row counts before and after."
  - "You will be able to stack tables with the same columns using pd.concat and then merge and aggregate the combined data to answer a question."
duration_minutes: 80
difficulty: intermediate
prerequisites: ["M02-L04"]
outcomes: ["OUT-M02-04"]
context_example: {region: india, description: "Monthly crop prices per mandi (mandi code, month, crop, price) joined to a mandi lookup table (mandi code, name, state), to compare prices by state; one mandi code is missing from the lookup."}
resources: ["RES-PANDAS-INTRO-COMBINE", "RES-PANDAS-MERGING"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Merging and joining

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m02-numpy-and-pandas/m02-l05-merging-and-joining/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read). Prerequisites: M02-L04 (filtering and grouping). You also use `try`/`except` from M01-L07 and dtypes from M02-L02.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser Python runner is available for lessons that use only standard Python. This lesson needs libraries (NumPy and pandas), so use option 3 (Colab or local Jupyter).
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account; NumPy and pandas are already installed there), or download it and run it in Jupyter on your own computer (needs Python, NumPy and pandas: `pip install numpy pandas`). It runs on any CPU in a few seconds and downloads nothing.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to combine two DataFrames on a key column with pd.merge and predict the number of rows produced by inner, left, right and outer joins.
2. You will be able to detect join problems (unmatched keys, duplicate keys, different key names or dtypes) using indicator=True, validate= and row counts before and after.
3. You will be able to stack tables with the same columns using pd.concat and then merge and aggregate the combined data to answer a question.

## Why it matters
A market analyst collects monthly tomato and onion prices from six mandis (wholesale markets). Each price row says only the mandi **code**, such as 101, the month, the crop and the price. The question is: *how do prices differ between states?* The state is not in the price table. It is in a second, small table, a **lookup** table, that lists each mandi code with its name and state. (All numbers and mandi names in this lesson are invented. The states are only labels.)

Real data is almost always split like this: orders in one table and products in another, patients in one and visits in another. To answer a question you must **join** the tables on a shared column. Joins are also one of the easiest places to make a silent mistake: a join can drop rows or copy rows without any error message, and every average after it is wrong. This lesson teaches the joins and the checks that catch those mistakes.

## Intuition first
A **merge** (or **join**) puts two tables side by side and matches rows that have the same value in a **key** column. Think of matching name cards on two desks: each card on the left desk looks for the card with the same code on the right desk. The question is what to do with cards that find no partner. The `how` argument answers it:

| `how=` | keeps | rows from the tiny tables below |
|---|---|---|
| `"inner"` (the default) | only keys found in **both** tables | 2 |
| `"left"` | every row of the **left** table | 4 |
| `"right"` | every row of the **right** table | 4 |
| `"outer"` | every row of **both** tables | 6 |

![Two small tables: left with codes 101, 102, 103, 104; right with codes 101, 102, 105, 106. Inner join keeps 101 and 102 (2 rows); left join keeps 101 to 104 (4 rows, state NaN for 103 and 104); right join keeps 101, 102, 105, 106 (4 rows, price NaN for 105 and 106); outer join keeps all six codes (6 rows).](four-joins.svg)

**Text description of the diagram.** At the top are two small tables. The left table has the codes 101, 102, 103 and 104, each with a price. The right table has the codes 101, 102, 105 and 106, each with a state. Codes 101 and 102 are in both tables. Below are four boxes. Inner join: codes 101 and 102, 2 rows. Left join: codes 101, 102, 103 and 104, 4 rows; the state of 103 and 104 is NaN. Right join: codes 101, 102, 105 and 106, 4 rows; the price of 105 and 106 is NaN. Outer join: all six codes, 6 rows. Because each key appears once per table, no join creates extra rows.

That last sentence matters. If a key appears **twice** in one table, each matching row on the other side is paired with **both** copies, and the result gets **more** rows. Step 5 shows this.

Here are the same tiny tables and all four joins in code. The notebook runs this cell before the worked example:

```python
left = pd.DataFrame({"code": [101, 102, 103, 104], "price": [31.5, 29.0, 27.5, 30.0]})
right = pd.DataFrame({"code": [101, 102, 105, 106],
                      "state": ["Maharashtra", "Maharashtra", "Andhra Pradesh", "Andhra Pradesh"]})
for how in ["inner", "left", "right", "outer"]:
    result = pd.merge(left, right, on="code", how=how)
    print(how, "join:", len(result), "rows")
    print(result)
    print()
```

```text
inner join: 2 rows
   code  price        state
0   101   31.5  Maharashtra
1   102   29.0  Maharashtra

left join: 4 rows
   code  price        state
0   101   31.5  Maharashtra
1   102   29.0  Maharashtra
2   103   27.5          NaN
3   104   30.0          NaN

right join: 4 rows
   code  price           state
0   101   31.5     Maharashtra
1   102   29.0     Maharashtra
2   105    NaN  Andhra Pradesh
3   106    NaN  Andhra Pradesh

outer join: 6 rows
   code  price           state
0   101   31.5     Maharashtra
1   102   29.0     Maharashtra
2   103   27.5             NaN
3   104   30.0             NaN
4   105    NaN  Andhra Pradesh
5   106    NaN  Andhra Pradesh
```

`NaN` in a result means "no partner was found", not "the source data was bad". With an outer join, pandas sorts the result by the key.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed (pandas 3.1.1; with pandas 2.x a few type names in messages look slightly different, for example `object` instead of `str`).

### Step 0 -- the data
The first code cell of the notebook builds every invented table with fixed seeds: `prices` (144 rows: 6 mandi codes x 12 months x 2 crops), `lookup` (5 rows; **code 106 is missing on purpose**), a small online shop (`products`, `customers`, `orders`; **one product id is typed twice in `products` by mistake**), and two regional sales tables for one quarter, `east_q1` and `west_q1`.

```text
pandas 3.1.1
prices     (144, 4)
lookup     (5, 3)
products   (12, 4)
customers  (8, 2)
orders     (300, 4)
east_q1    (40, 2)
west_q1    (35, 2)
```

### Step 1 -- the question and the two tables
```python
print(prices.head(3))
print()
print(lookup)
```

```text
   mandi_code  month    crop  price
0         101      1  tomato  34.08
1         101      2  tomato  37.53
2         101      3  tomato  27.64

   mandi_code  mandi_name           state
0         101   Riverside     Maharashtra
1         102     Hilltop     Maharashtra
2         103  Old Bridge       Karnataka
3         104    Lakeview       Karnataka
4         105    Junction  Andhra Pradesh
```

### Step 2 -- an inner join, and the rows it drops
`pd.merge(left_table, right_table, on="key")` matches rows by key. Without `how=`, it does an **inner** join, so price rows whose code is not in the lookup disappear without any message. Always compare row counts before and after. `isin` (M02-L04) finds the codes that have no partner, and `.unique()` lists each different value once.

```python
inner = pd.merge(prices, lookup, on="mandi_code")      # how="inner" is the default
print(len(prices), "price rows ->", len(inner), "rows after the inner join")

unmatched = ~prices["mandi_code"].isin(lookup["mandi_code"])
print("codes with no match in lookup:", prices.loc[unmatched, "mandi_code"].unique().tolist())
print()
print(inner.groupby("state")["price"].mean().round(2))
```

```text
144 price rows -> 120 rows after the inner join
codes with no match in lookup: [106]

state
Andhra Pradesh    23.40
Karnataka         26.60
Maharashtra       28.75
Name: price, dtype: float64
```

The state averages above quietly leave out every price of mandi 106. That may be acceptable, but it should be your decision, not an accident.

### Step 3 -- see where each row came from: indicator=True
`indicator=True` adds a column called `_merge` that says, for each result row, whether its key was found in `both` tables, only in the left table (`left_only`) or only in the right table (`right_only`). Here it is on the tiny tables with an outer join:

```python
flagged = pd.merge(left, right, on="code", how="outer", indicator=True)
print(flagged)
print()
print(flagged["_merge"].value_counts())
```

```text
   code  price           state      _merge
0   101   31.5     Maharashtra        both
1   102   29.0     Maharashtra        both
2   103   27.5             NaN   left_only
3   104   30.0             NaN   left_only
4   105    NaN  Andhra Pradesh  right_only
5   106    NaN  Andhra Pradesh  right_only

_merge
left_only     2
right_only    2
both          2
Name: count, dtype: int64
```

`value_counts()` counts each label, so you can see at once how many rows found no partner.

### Step 4 -- different key names and different dtypes
Sometimes the key has another name in the second table, and it was read as text, for example from a file. `rename(columns={"old": "new"})` gives a column a new name (here we use it to build such a table). `left_on=` and `right_on=` name the key column in each table. But the **dtypes** (M02-L02) must agree too: the number `101` never equals the text `"101"`.

```python
lookup_text = lookup.rename(columns={"mandi_code": "code"})
lookup_text["code"] = lookup_text["code"].astype(str)      # as if read from a text file
print(lookup_text["code"].tolist())

try:
    pd.merge(prices, lookup_text, left_on="mandi_code", right_on="code")
except ValueError as error:
    print("ValueError:", error)

lookup_text["code"] = lookup_text["code"].astype(int)      # fix: same dtype on both sides
fixed = pd.merge(prices, lookup_text, left_on="mandi_code", right_on="code")
print(len(fixed), "rows; columns:", fixed.columns.tolist())
```

```text
['101', '102', '103', '104', '105']
ValueError: You are trying to merge on int64 and str columns for key 'mandi_code'. If you wish to proceed you should use pd.concat
120 rows; columns: ['mandi_code', 'month', 'crop', 'price', 'code', 'mandi_name', 'state']
```

The printed list shows quotes: the codes are text. pandas refuses to merge a number column with a text column. (Its message suggests `pd.concat`; ignore that advice here, because concat does something else, as Step 8 shows. The fix is to give both key columns the same dtype.) After `astype(int)` the merge works. With `left_on`/`right_on`, both key columns are kept: `mandi_code` and `code`.

### Step 5 -- duplicate keys multiply rows
Imagine someone typed mandi 102 twice into a lookup. `duplicated()` marks every row whose key already appeared above it; `.sum()` counts them.

```python
lookup_dup = pd.DataFrame({
    "mandi_code": [101, 102, 102, 103, 104, 105],          # 102 typed twice
    "mandi_name": ["Riverside", "Hilltop", "Hilltop", "Old Bridge", "Lakeview", "Junction"],
    "state": ["Maharashtra", "Maharashtra", "Maharashtra", "Karnataka", "Karnataka", "Andhra Pradesh"],
})
print("duplicated codes in lookup_dup:", lookup_dup["mandi_code"].duplicated().sum())
dup = pd.merge(prices, lookup_dup, on="mandi_code", how="left")
print(len(prices), "price rows ->", len(dup), "rows after the left join")
```

```text
duplicated codes in lookup_dup: 1
144 price rows -> 168 rows after the left join
```

A left join should have exactly as many rows as its left table when every key is unique on the right. Here 144 rows became 168: each of the 24 prices of mandi 102 now appears twice, so every sum or average that uses them is wrong. No error, no warning.

### Step 6 -- let pandas check for you: validate=
`validate="many_to_one"` promises: *many left rows may share a key, but each key appears at most once on the right*. If the promise is false, pandas stops with a `MergeError` instead of quietly copying rows. The other options are `"one_to_one"`, `"one_to_many"` and `"many_to_many"`. We catch the error with `try`/`except` and print only its first line.

`drop_duplicates()` removes every row that is an exact copy of an earlier row. (If two rows had the same code but *different* details, you would first have to find out which one is right.)

```python
try:
    pd.merge(prices, lookup_dup, on="mandi_code", how="left", validate="many_to_one")
except pd.errors.MergeError as error:
    print("MergeError:", str(error).splitlines()[0])

lookup_fixed = lookup_dup.drop_duplicates()
print(len(lookup_dup), "->", len(lookup_fixed), "lookup rows; codes unique:", lookup_fixed["mandi_code"].is_unique)
checked = pd.merge(prices, lookup_fixed, on="mandi_code", how="left", validate="many_to_one")
print(len(prices), "price rows ->", len(checked), "rows")
```

```text
MergeError: Merge keys are not unique in right dataset; not a many-to-one merge
6 -> 5 lookup rows; codes unique: True
144 price rows -> 144 rows
```

### Step 7 -- a row-count checklist for every merge
1. **Before:** how many rows does each table have? Is the key unique where it should be (`is_unique`)? Do the key dtypes match?
2. **Merge** with an explicit `how=`, a `validate=`, and, while you check, `indicator=True`.
3. **After:** is the row count what you expected? How many rows are `left_only` or `right_only`?

Here is the checklist on a clean merge, orders with customers:

```python
print("orders:", len(orders), "| customers:", len(customers),
      "| customer ids unique:", customers["customer_id"].is_unique)
orders_customers = pd.merge(orders, customers, on="customer_id", how="left",
                            indicator=True, validate="many_to_one")
print("after the merge:", len(orders_customers), "rows")
print(orders_customers["_merge"].value_counts())
```

```text
orders: 300 | customers: 8 | customer ids unique: True
after the merge: 300 rows
_merge
both          300
left_only       0
right_only      0
Name: count, dtype: int64
```

300 rows before and 300 after, every row `both`: this merge is safe. Remove the helper column when you are done, for example with `orders_customers.drop(columns="_merge")`.

A short note: if keys are duplicated on **both** sides (a *many-to-many* join), the result can grow very fast. That is almost always a mistake in everyday analysis; `validate=` catches it too. pandas also has `DataFrame.join`, which matches on the index instead of a column; this lesson uses `pd.merge` only.

### Step 8 -- stacking tables with pd.concat
`merge` puts tables **side by side** and matches rows by key. `pd.concat([a, b])` puts tables with the **same columns** **on top of each other**. `ignore_index=True` numbers the rows of the result 0, 1, 2, ...; without it, the original row labels are kept and can repeat.

```python
north = pd.DataFrame({"mandi_code": [101, 102], "price": [31.0, 29.5]})
south = pd.DataFrame({"mandi_code": [103, 104, 105], "price": [27.0, 28.5, 26.0]})

print(pd.concat([north, south]))              # labels 0, 1, 0, 1, 2: they repeat
print()
stacked = pd.concat([north, south], ignore_index=True)
print(stacked)
print(len(north), "+", len(south), "=", len(stacked), "rows; labels unique:", stacked.index.is_unique)
```

```text
   mandi_code  price
0         101   31.0
1         102   29.5
0         103   27.0
1         104   28.5
2         105   26.0

   mandi_code  price
0         101   31.0
1         102   29.5
2         103   27.0
3         104   28.5
4         105   26.0
2 + 3 = 5 rows; labels unique: True
```

Repeated labels are a trap: `.loc[0]` on the first result would return two rows. After stacking, check that the new length is the sum of the parts.

## Exercises
Do these in the notebook (option 3): this lesson needs pandas, so the exercises do not run in the in-browser runner. Each exercise has a starter cell and a check cell. Write your code in the starter cell, run it, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: run the setup cell (the first code cell) and your own cell first. When your answer is right, the check prints `Correct!`.

### Warm-up
**Keep every price row.** Create `merged`: a **left** join of `prices` (left) with `lookup` (right) on `mandi_code`, so that no price row is lost. Price rows whose code is not in the lookup get `NaN` in `state`. The check tests the row count and the number of rows without a state.

### Practice
**Fix a duplicate product id.** The starter cell tries to merge `orders` with the product table using `indicator=True` and `validate="many_to_one"`. While `products` still contains its duplicated row, the merge stops with a `MergeError` (caught by `try`/`except`, so the notebook keeps running). Run the cell once as it is and read the message.

Then change **only the marked line**: make `products_clean` a version of `products` without the duplicated row, and run the cell again. Find the duplicate first instead of guessing. The check tests that every product id is now unique, that no other product was lost, and that the merge kept every order exactly once with every row marked `both`.

### Challenge
**Revenue by category for the whole quarter.** `east_q1` and `west_q1` hold one quarter's sales from two regions, with the columns `product_id` and `quantity`. Build:

1. `all_sales`: both tables stacked into one, with rows numbered 0, 1, 2, ...;
2. `revenue_by_category`: a **Series** with one value per product category, the total revenue (quantity times price), sorted from the largest to the smallest.

The prices and categories are in the product table. Use your `products_clean` from the practice (finish the practice first) and check the row count after every step. The check also notices if one product is counted twice.

## Common mistakes

### Expecting a merge never to change the number of rows
**What happens:** after a merge, a sum or count is too high, or some rows are gone. **Why:** a duplicate key on the other side copies rows (Step 5), and an inner join drops rows without a partner (Step 2). **Fix:** compare `len()` before and after every merge, check `is_unique` on the key that should be unique, and add `validate=`.

### Assuming the default join is a left join
**What happens:** rows disappear without any message. **Why:** `pd.merge` uses `how="inner"` when you do not say otherwise. **Fix:** always write `how=` explicitly, so you and your readers can see which rows are kept.

### Merging keys with different dtypes
**What happens:** `ValueError: You are trying to merge on int64 and str columns ...` (or, in some cases, no matches at all). **Why:** the number `101` and the text `"101"` are different values. **Fix:** check `dtypes` on both sides and convert one key, for example with `astype(int)` or `astype(str)`, before merging.

### Using concat to add columns from another table
**What happens:** the result has the rows of both tables (for example twice as many) and lots of `NaN`, instead of new columns. **Why:** `concat` stacks rows by position and column labels; it does not match rows by key. **Fix:** use `pd.merge` to bring in columns that belong to a key (a state for each mandi code); use `pd.concat` only to stack tables with the same columns.

### Reading NaN after a left join as bad data
**What happens:** someone "cleans" the NaN by dropping or filling it and hides the real problem. **Why:** NaN after a left join means "this key had no partner in the right table" (mandi 106 is missing from the lookup), not that the left data is wrong. **Fix:** use `indicator=True` to count `left_only` rows, then decide: complete the lookup, keep the rows marked as unknown, or drop them on purpose.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** The left table has 5 rows with 5 different keys. The right table has 3 rows; each of its keys matches exactly one left row. How many rows do an inner join and a left join give?

- **A.** inner 5, left 5
- **B.** inner 3, left 3
- **C.** inner 3, left 5
- **D.** inner 5, left 3

<details><summary>Show answer</summary>

**Answer:** C. inner 3, left 5

An inner join keeps only keys found in both tables: 3 rows. A left join keeps every row of the left table: 5 rows, and the 2 rows without a match get NaN in the right table's columns. Neither join adds rows here, because every key appears at most once on the right.

</details>

**Question 2.** What does this code print?

```python
import pandas as pd
orders = pd.DataFrame({"product_id": [1, 2, 2]})
products = pd.DataFrame({"product_id": [1, 2, 2], "name": ["pen", "cup", "cup"]})
print(len(pd.merge(orders, products, on="product_id")))
```

<details><summary>Show answer</summary>

**Answer:** `5`

Each left row is paired with every matching right row. Product 1: 1 x 1 = 1 row. Product 2: 2 orders x 2 product rows = 4 rows. Total 5 rows from 3 orders: the duplicate key multiplied the rows. validate="many_to_one" would have stopped this merge with a MergeError.

</details>

**Question 3.** You merge with `validate="one_to_one"`, and one key appears twice in the right table. What happens?

- **A.** pandas keeps the first copy and merges normally
- **B.** pandas stops with a MergeError that says the keys are not unique
- **C.** the duplicate row gets NaN
- **D.** nothing: validate only prints a warning

<details><summary>Show answer</summary>

**Answer:** B. pandas stops with a MergeError that says the keys are not unique

validate= is a check, not a fix. If the keys do not have the promised shape, pandas raises pandas.errors.MergeError and produces no result. You then decide how to fix the data, for example with drop_duplicates() when the second row is an exact copy.

</details>

**Question 4.** You have two files, `sales_jan` and `sales_feb`, with exactly the same columns, and you want one table with all the rows. What do you use?

- **A.** `pd.merge(sales_jan, sales_feb, on="order_id")`
- **B.** `pd.concat([sales_jan, sales_feb], ignore_index=True)`
- **C.** `pd.merge(sales_jan, sales_feb, on="order_id", how="outer")`
- **D.** `sales_jan + sales_feb`

<details><summary>Show answer</summary>

**Answer:** B. `pd.concat([sales_jan, sales_feb], ignore_index=True)`

Stacking rows from tables with the same columns is concat. ignore_index=True numbers the new rows 0, 1, 2, ... A merge matches rows by key and puts columns side by side: January and February orders share no order ids, so an inner merge gives no rows. Option C matches by `order_id` and puts the two months side by side, with `_x` and `_y` columns and NaN everywhere else: still not one stacked table. `+` adds numbers cell by cell; it does not stack rows.

</details>

**Question 5.** `left["id"]` holds the numbers 1, 2, 3 (int64). `right["id"]` holds the same codes as text: `"1"`, `"2"`, `"3"`. What does `pd.merge(left, right, on="id")` do?

- **A.** It matches 1 with "1" and so on, and gives 3 rows
- **B.** It stops with a ValueError because the two key columns have different dtypes; give them the same dtype first
- **C.** It gives an empty table, because a number never equals a text
- **D.** It keeps both key columns, named id_x and id_y

<details><summary>Show answer</summary>

**Answer:** B. It stops with a ValueError because the two key columns have different dtypes; give them the same dtype first

pandas refuses to merge a number key with a text key: it raises a ValueError (`You are trying to merge on int64 and str columns for key 'id'` in pandas 3; pandas 2 writes `object` instead of `str`). It does not quietly return an empty table or rename the keys. The fix, as in Step 4, is the same dtype on both sides, for example `right["id"] = right["id"].astype(int)`. If the key columns also have different names, add `left_on=` and `right_on=`.

</details>


## Go deeper
- [pandas getting started tutorials: How to combine data from multiple tables](https://pandas.pydata.org/docs/getting_started/intro_tutorials/08_combine_dataframes.html) -- pandas development team; free public documentation, no account needed. The page states no licence itself; the pandas source repository is BSD-3-Clause, so we only link to it. A short beginner tutorial on `concat` and `merge` with air-quality data; a good second explanation of Steps 2 and 8.
- [pandas user guide: Merge, join, concatenate and compare](https://pandas.pydata.org/docs/user_guide/merging.html) -- pandas development team; free public documentation, same licence situation. The full reference, with diagrams of every join type and the `validate` and `indicator` options. Read the `concat()` and `merge()` sections; `merge_ordered`, `merge_asof` and `compare` go beyond this lesson.
