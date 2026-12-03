---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M03-L01"
title: "Descriptive statistics"
module: "M03"
objectives:
  - "You will be able to compute measures of centre (mean, median, mode) and spread (range, variance, standard deviation, quartiles and IQR) with pandas, and explain what each one says about the data."
  - "You will be able to choose between mean and median, and between standard deviation and IQR, for skewed data or data with outliers, and flag outliers with the 1.5 x IQR rule."
  - "You will be able to summarise a numeric column per group with groupby and describe or agg, and write a two-sentence plain-language summary of the result."
duration_minutes: 80
difficulty: beginner
prerequisites: ["M02-L04", "M00-L04"]
outcomes: ["OUT-M03-01"]
context_example: {region: global, description: "Food-delivery times in minutes for one week in three cities: most deliveries take 25-40 minutes, but a few take over 2 hours, so the mean and the median tell different stories."}
resources: ["RES-PANDAS-INTRO-STATS", "RES-PYDOCS-STATISTICS"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Descriptive statistics

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m03-statistics-visualisation-ml-workflow/m03-l01-descriptive-statistics/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read). Prerequisites: M02-L04 (filtering and grouping) and M00-L04 (probability: outcomes, chance and the idea of a distribution).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces, and the one figure is also described in words. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only. This lesson needs libraries (NumPy, pandas and matplotlib), so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account; NumPy, pandas and matplotlib are preinstalled), or download it and run it in Jupyter on your own computer (needs Python, NumPy, pandas and matplotlib). It runs on any CPU in a few seconds and downloads nothing.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to compute measures of centre (mean, median, mode) and spread (range, variance, standard deviation, quartiles and IQR) with pandas, and explain what each one says about the data.
2. You will be able to choose between mean and median, and between standard deviation and IQR, for skewed data or data with outliers, and flag outliers with the 1.5 x IQR rule.
3. You will be able to summarise a numeric column per group with groupby and describe or agg, and write a two-sentence plain-language summary of the result.

## Why it matters
A food-delivery app records how long each order takes, from "order placed" to "food at the door". In one week it has 900 orders from three cities. Most deliveries take 25 to 40 minutes, but now and then a rider gets stuck and an order takes more than two hours. (In this lesson all data is invented and generated with a fixed seed. The city names Pune, Accra and Lisbon are only labels; the numbers say nothing about real cities or companies.)

The product team wants to show customers one number: "usually delivered in ... minutes". Which number should it be? The average? You will see in Step 2 that the average is pulled up by the few very slow orders, so most customers get their food *faster* than the average. A different number, the median, describes the typical order better.

**Descriptive statistics** are a few well-chosen numbers that describe a column of data: where its centre is, how spread out it is, and whether a few unusual values distort the picture. Every later step in machine learning is read through them: you check them before you plot, before you scale features (M03-L04) and when you compare a model's errors.

## Intuition first
Picture the values as dots on a number line. Two questions describe them:

- **Where is the centre?** The **mean** is the balance point: add all values, divide by how many there are. The **median** is the middle dot after sorting: half of the values are below it, half above. The **mode** is the value that occurs most often.
- **How spread out are they?** The **range** is the distance from the smallest to the largest dot. The **standard deviation** says how far a typical dot is from the mean. The **IQR** (interquartile range) is the width of the band that holds the middle half of the dots.

![Seven waiting times on a number line: six between 22 and 31 minutes and one at 95. The median line at 27 sits among the six; the mean line at 36.4 is pulled to the right by the 95. A grey box from 25 to 30.5 shows the IQR of 5.5.](centre-and-spread.svg)

**Text description of the diagram.** A number line runs from 20 to 100 minutes. There are seven dots: 22, 25, 25, 27, 30, 31 and, far to the right, 95. A dashed line at 27 marks the median: three dots are below it and three above. A solid line at 36.4 marks the mean: the single value 95 pulls it to the right, so six of the seven dots lie below the mean. A grey box under the line runs from Q1 = 25 to Q3 = 30.5 and is labelled "IQR = Q3 - Q1 = 5.5, the middle half". The 95 lies far outside the box.

The picture shows the main idea of this lesson. One extreme value moves the mean a lot, but it hardly moves the median or the IQR, because they depend only on the *order* of the values in the middle. Numbers that are not easily moved by a few extreme values are called **robust**.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed (pandas 3.1.1, numpy 2.5.5, matplotlib 3.11.2).

### Step 0 -- the data
The first cell of the notebook builds two invented tables with fixed seeds (`np.random.default_rng(100)` and `np.random.default_rng(6)`), so everyone gets the same numbers. `deliveries` has 900 delivery times in minutes, 300 per city; about 1 order in 100 gets a long extra delay. `rainfall` has the monthly rainfall in millimetres (mm) of six invented districts, with a monsoon peak from June to September. It also imports Matplotlib for the one figure in Step 6.

```text
pandas 3.1.1
deliveries: (900, 2)  rainfall: (72, 3)
```

### Step 1 -- look at the data, then the centre
One row of `deliveries` is one order. One row of `rainfall` is one district in one month.

```python
print(deliveries.head(3))
print()
print(rainfall.head(3))
```

```text
   city  minutes
0  Pune     24.4
1  Pune     33.6
2  Pune     37.4

  district  month  rain_mm
0  Ambapur      1     21.3
1  Ambapur      2      6.2
2  Ambapur      3     16.9
```

Start with seven waiting times at one cafe (the numbers in the diagram). The **mean** adds all values and divides by how many there are: 255 / 7 = 36.4. The **median** sorts the values and takes the middle one: the 4th of 7 is 27. (With an even number of values, the median is the average of the two middle values.) The **mode** is the most frequent value: 25 appears twice. `mode()` returns a Series, because several values can be equally frequent; `.tolist()` prints it as a list.

```python
waits = pd.Series([22, 25, 25, 27, 30, 31, 95])   # minutes, one cafe, one morning
print("mean:  ", round(waits.mean(), 1))
print("median:", waits.median())
print("mode:  ", waits.mode().tolist())
```

```text
mean:   36.4
median: 27.0
mode:   [25]
```

### Step 2 -- the mean and the median tell different stories
Now all 900 deliveries. One new trick: a comparison such as `deliveries["minutes"] < all_mean` gives a True/False Series (M02-L04), and its **mean** is the share of `True` values, because `True` counts as 1 and `False` as 0. Multiplying by 100 turns the share into a percentage.

```python
all_mean = deliveries["minutes"].mean()
all_median = deliveries["minutes"].median()
share_below_mean = (deliveries["minutes"] < all_mean).mean() * 100
print("mean of all orders:  ", round(all_mean, 1), "minutes")
print("median of all orders:", all_median, "minutes")
print("orders faster than the mean:", round(share_below_mean, 1), "%")
```

```text
mean of all orders:   33.8 minutes
median of all orders: 31.15 minutes
orders faster than the mean: 61.8 %
```

More than 6 orders in 10 arrive faster than the mean. The few very slow orders pull the mean up, so "usually delivered in 34 minutes" would overstate the wait for most customers. The median, about 31 minutes, is the honest "typical" time: half of the orders were faster, half slower. When the long tail of values is on the right, as here, the data is called **right-skewed**, and the mean is usually larger than the median.

### Step 3 -- spread: range, variance, standard deviation
Back to the seven cafe waits.

- **Range** = max - min: 95 - 22 = 73 minutes.
- **Variance**: for each value, take its distance from the mean and square it; then average these squares. (pandas divides by n - 1 instead of n; see below.) Its unit is "minutes squared", which is hard to read.
- **Standard deviation (std)** = the square root of the variance. It is back in minutes and says how far a typical value is from the mean. It is *not* the largest distance: the 95 is almost 59 minutes from the mean, more than twice the std.

```python
print("range:   ", waits.max() - waits.min())
print("variance:", round(waits.var(), 1))
print("std:     ", round(waits.std(), 1))
no_slow = waits[waits < 90]          # the same waits without the 95-minute one
print("std without the 95:", round(no_slow.std(), 1))
```

```text
range:    73
variance: 676.6
std:      26.0
std without the 95: 3.4
```

One value changes the standard deviation from 3.4 to 26.0 minutes. Like the mean, the standard deviation is **not robust**: it squares the distances, so one far-away value counts a lot.

**pandas and NumPy do not agree.** There are two formulas for the standard deviation. The *population* formula divides the sum of squares by n. The *sample* formula divides by n - 1; it is the usual choice when your data is a sample of a bigger population (this course will not go into why). pandas uses the sample formula by default and NumPy the population formula. The setting is called `ddof` ("delta degrees of freedom"): the number subtracted from n.

```python
small = [3, 5, 7, 9]
print("pandas .std():        ", round(pd.Series(small).std(), 3))
print("NumPy np.std():       ", round(float(np.std(small)), 3))
print("pandas .std(ddof=0):  ", round(pd.Series(small).std(ddof=0), 3))
print("NumPy np.std(ddof=1): ", round(float(np.std(small, ddof=1)), 3))
```

```text
pandas .std():         2.582
NumPy np.std():        2.236
pandas .std(ddof=0):   2.236
NumPy np.std(ddof=1):  2.582
```

Both libraries can do both; only the defaults differ. With many values the difference is tiny, but with a handful it is clearly visible. In this course we use the pandas default unless a task says otherwise.

### Step 4 -- quartiles and the IQR
The **quartiles** cut the sorted values into four parts with the same number of values. **Q1** is the value with a quarter of the data below it, **Q2** is the median, **Q3** has three quarters below it. In pandas they are *quantiles*: `quantile(0.25)`, `quantile(0.5)` and `quantile(0.75)`. When a quartile falls between two values, pandas takes a point between them; that is why Q3 is 30.5, between 30 and 31.

**IQR = Q3 - Q1**: the width of the band that holds the middle half of the values.

```python
q1 = waits.quantile(0.25)
q3 = waits.quantile(0.75)
print("Q1:", q1, " median:", waits.quantile(0.5), " Q3:", q3)
print("IQR = Q3 - Q1 =", q3 - q1)
```

```text
Q1: 25.0  median: 27.0  Q3: 30.5
IQR = Q3 - Q1 = 5.5
```

The IQR is 5.5 minutes. The 95 does not change the IQR at all, while it raised the std from 3.4 to 26.0: the IQR is robust.

### Step 5 -- describe() in one call
`describe()` (M02-L02) prints most of these numbers at once: the count, mean, std (pandas default), min, the three quartiles (25%, 50%, 75%) and max. Here it is for all 72 monthly rainfall values. `.round(1)` only shortens the printout.

```python
print(rainfall["rain_mm"].describe().round(1))
```

```text
count     72.0
mean     131.6
std      219.3
min        0.8
25%        8.4
50%       22.4
75%      145.6
max      964.5
Name: rain_mm, dtype: float64
```

Read it like a story. The median month has 22.4 mm of rain, but the mean is 131.6 mm, almost six times as much, and the std (219.3) is larger than the mean. Q3 (145.6) is far from the max (964.5). All of these say the same thing: most months are dry, and a few monsoon months are extremely wet. The data is strongly right-skewed, so the median and the IQR describe a typical month better than the mean and the std.

### Step 6 -- see the skew
A histogram counts how many values fall into each band (each *bin*) of the number line. The code below is given; you will learn Matplotlib properly in the next lesson. The two vertical lines differ in style (solid and dashed), not only in colour, and the printed sentence under the figure describes it in words.

```python
# Given code: Matplotlib is taught properly in M03-L02.
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.hist(deliveries["minutes"], bins=40, color="#56B4E9", edgecolor="white")
ax.axvline(all_mean, color="#000000", linestyle="-", linewidth=2, label=f"mean {all_mean:.1f} min")
ax.axvline(all_median, color="#D55E00", linestyle="--", linewidth=2, label=f"median {all_median:.1f} min")
ax.set_title("Delivery times, all 900 orders")
ax.set_xlabel("Delivery time (minutes)")
ax.set_ylabel("Number of orders")
ax.legend()
plt.show()

typical = ((deliveries["minutes"] >= 25) & (deliveries["minutes"] <= 40)).mean() * 100
print(f"Text description: {typical:.0f}% of orders take 25 to 40 minutes; a thin tail on the right "
      f"reaches {deliveries['minutes'].max()} minutes. The mean (solid line) lies to the right of the median (dashed line).")
```

![Histogram of 900 delivery times. A tall hump of bars between about 25 and 40 minutes, then a long thin tail of a few orders reaching about 190 minutes. A solid black line marks the mean at 33.8 minutes, a dashed orange line the median at 31.1 minutes, slightly to the left.](delivery-histogram.png)

```text
Text description: 67% of orders take 25 to 40 minutes; a thin tail on the right reaches 190.5 minutes. The mean (solid line) lies to the right of the median (dashed line).
```

**Text description of the figure.** The x-axis shows the delivery time in minutes (from about 15 to 190), the y-axis the number of orders in each bin. Most bars form one hump between 25 and 40 minutes. To the right, a long, almost empty tail holds a few orders between 100 and 190 minutes. The solid black line (mean, 33.8 minutes) is to the right of the dashed orange line (median; the legend shows 31.1, the exact value is 31.15): the tail pulls the mean. The slowest orders are single orders, so their bars are only one order high and hard to see.

### Step 7 -- flag unusual values with the 1.5 x IQR rule
How do you decide that a value is "unusual"? A common rule uses the IQR:

- the **low fence** is Q1 - 1.5 x IQR,
- the **high fence** is Q3 + 1.5 x IQR,
- a value below the low fence or above the high fence is flagged as an **outlier**.

The 1.5 is a convention that many people use (it is also how box plots in M03-L03 decide which points to draw separately). It is not a law of nature. Here it is for the 12 months of one district. `.copy()` (M02-L01) makes a separate table, so adding a column does not touch `rainfall`. The `|` combines the two conditions, "below the low fence" *or* "above the high fence" (M02-L04).

```python
one = rainfall[rainfall["district"] == "Belgaon"].copy()
q1 = one["rain_mm"].quantile(0.25)
q3 = one["rain_mm"].quantile(0.75)
iqr = q3 - q1
low_fence = q1 - 1.5 * iqr
high_fence = q3 + 1.5 * iqr
print("fences:", round(low_fence, 1), "to", round(high_fence, 1), "mm")
one["unusual"] = (one["rain_mm"] < low_fence) | (one["rain_mm"] > high_fence)
print(one[one["unusual"]])
```

```text
fences: -205.4 to 380.4 mm
   district  month  rain_mm  unusual
18  Belgaon      7    596.6     True
```

The low fence is negative: no month can be below it, because rainfall cannot be negative. One month, July, is flagged. Is it an error? No: it is the monsoon, the most important event in this district's year. **Never delete flagged values automatically.** First ask: is this a data error (a typo, a broken sensor, minutes typed as seconds) or a real event? A 3-hour delivery is real too; a customer waited 3 hours.

What changes when the flagged month is left out? `~` turns `True` into `False` (M02-L04), so `~one["unusual"]` keeps the other 11 months.

```python
kept = one.loc[~one["unusual"], "rain_mm"]
print("mean:  ", round(one["rain_mm"].mean(), 1), "  without the flagged month:", round(kept.mean(), 1))
print("median:", one["rain_mm"].median(), "  without the flagged month:", kept.median())
```

```text
mean:   114.6   without the flagged month: 70.8
median: 50.7   without the flagged month: 32.2
```

Both numbers drop, because July was the largest value. But the mean drops by about 44 mm, the median by about 18 mm. With only 12 values the median still moves a little (the middle position shifts by half a place), but much less than the mean.

**Which numbers to report?** Use the **mean and standard deviation** for roughly symmetric data without extreme values. Use the **median and IQR** for skewed data or data with outliers, such as delivery times, rainfall, incomes or house prices. If in doubt, report both and say why they differ.

### Step 8 -- one summary row per group
A table with one row per group puts the numbers side by side. Named aggregation (M02-L04) can use your own function too: `iqr_of` receives the values of one group as a Series and returns one number. `n=("rain_mm", "size")` counts the rows of each group.

```python
def iqr_of(values):
    """Interquartile range of a Series: Q3 - Q1."""
    return values.quantile(0.75) - values.quantile(0.25)

by_district = (
    rainfall.groupby("district")
    .agg(n=("rain_mm", "size"), median=("rain_mm", "median"), iqr=("rain_mm", iqr_of))
    .sort_values("median", ascending=False)
)
print(by_district.round(1))
```

```text
               n  median    iqr
district                       
Belgaon       12    50.7  146.5
Ambapur       12    38.8  164.8
Chandrapalli  12    28.7  257.0
Ferozkot      12    25.2  312.0
Devnagar      12    14.0   78.1
Elampur       12     8.7   15.4
```

Then say it in plain words. The f-string (M01-L02) takes the district and the numbers from the table, so the sentence stays right if the data changes. `:.0f` rounds a number to whole units in the text.

```python
wettest = by_district.index[0]
wet_median = by_district["median"].iloc[0]
text = (f"{wettest} has the highest median monthly rainfall, {wet_median:.0f} mm, "
        f"but its months vary a lot (IQR {by_district['iqr'].iloc[0]:.0f} mm). "
        f"Each district has only {by_district['n'].min()} months of data, so treat these as rough comparisons.")
print(text)
```

```text
Belgaon has the highest median monthly rainfall, 51 mm, but its months vary a lot (IQR 146 mm). Each district has only 12 months of data, so treat these as rough comparisons.
```

A good plain-language summary names the group, gives the key number with its unit, and adds one caution (spread, group size or a special event).

**Always look at the group sizes.** Here is a tiny invented table: a big shop with 500 orders and a new shop with only 6.

```python
orders = pd.DataFrame({
    "shop": ["big"] * 500 + ["new"] * 6,
    "minutes": [30] * 250 + [34] * 250 + [20, 22, 25, 26, 60, 62],
})
print(orders.groupby("shop")["minutes"].agg(["size", "median", "std"]).round(1))
```

```text
      size  median   std
shop                    
big    500    32.0   2.0
new      6    25.5  19.6
```

The new shop's median looks better (25.5 against 32 minutes). But 6 orders are too few to be sure: two more slow orders could change its median completely, and its std is much larger. Put `n` in every group summary, and be careful with conclusions about small groups.

## Exercises
Do these in the notebook (option 3 above): the in-browser runner is not available for this lesson. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: run the setup cell (the first code cell) and your own cell first. When your answer is right, the check prints `Correct!`.

### Warm-up
**Six numbers for Pune.** The starter cell gives you `pune`, the delivery times of Pune only (a Series). Compute `mean_t`, `median_t`, `std_t` (the pandas default), `iqr_t` (Q3 - Q1), `range_t` (max - min) and `var_t` (the variance, pandas default). The starter also prints the mode of `pune`: with decimal numbers there can be a tie, or no repeated value at all. The check computes the same numbers in its own way and compares them with yours to 2 decimals. It also tells you if you used the wrong standard deviation formula or the range instead of the IQR. When you pass, it confirms whether the data is right-skewed.

### Practice
**Flag the slow Lisbon orders.** The starter gives you `lisbon`, a copy of the Lisbon rows.

1. Compute `q1`, `q3` and `iqr` of `lisbon["minutes"]`.
2. Add a True/False column `is_outlier` using the 1.5 x IQR rule (Step 7).
3. Compute `mean_all` and `median_all` (all Lisbon orders) and `mean_clean` and `median_clean` (only the orders that are not outliers).

Use the variables; do not type numbers. Before you run the check, predict: which moves more when the outliers are removed, the mean or the median? The check tests the number of flagged orders and all four values, and then confirms your prediction.

### Challenge
**A per-city summary in two sentences.** Build `summary`: one row per city, with the columns `n` (number of orders), `median`, `iqr` and `pct_over_60` in that order. `pct_over_60` is the **percentage** (0 to 100) of the city's orders that took more than 60 minutes. Sort the rows from the fastest median to the slowest, and keep the city as the index.

Then write `summary_text`: two sentences for the product team that name the slowest city and give its median rounded to whole minutes. Take the city and the numbers from `summary`; do not type them. You can reuse `iqr_of` from Step 8 and need one more small function of your own for `pct_over_60`; both go into `agg`. Look back at Step 2 for how to turn "more than 60 minutes" into a percentage. The check tests the shape, the column names, every value, the sorting and that your text names the right city with the right rounded median.

## Common mistakes

### Treating the mean as "the typical value"
**What happens:** you report "orders usually take 34 minutes", but most customers waited less. **Why:** a few very large values pull the mean towards them (Step 2). **Fix:** look at the median as well. If the mean and the median differ clearly, the data is skewed; report the median (and the IQR) as the typical value, or report both and explain the difference.

### Expecting pandas `.std()` and `np.std()` to agree
**What happens:** the same four numbers give 2.582 in pandas and 2.236 in NumPy. **Why:** pandas divides by n - 1 (sample formula, `ddof=1`), NumPy by n (population formula, `ddof=0`). **Fix:** decide which you need and say so with `ddof=`: `series.std(ddof=0)` or `np.std(values, ddof=1)`. In this course use the pandas default unless a task says otherwise.

### Reading the standard deviation as the largest distance
**What happens:** "the std is 26 minutes, so no wait is more than 26 minutes from the mean" -- but the 95-minute wait is almost 59 minutes away. **Why:** the std is a *typical* distance (the square root of an average of squared distances), not a maximum. **Fix:** use min, max and the range for the extremes; use the std (or the IQR) for the typical spread.

### Removing every outlier automatically
**What happens:** the monsoon month or the 3-hour delivery disappears from the data, and the summary looks better than reality. **Why:** the 1.5 x IQR rule only *flags* values; it cannot tell an error from a real event. **Fix:** look at each flagged value. Correct or remove clear errors (a typo, an impossible value) and say so. Keep real events, and use robust numbers (median, IQR) so they do not distort the summary.

### Comparing groups without looking at their sizes
**What happens:** a shop with 6 orders seems faster than one with 500. **Why:** a small group's median and mean can change a lot with one or two more values. **Fix:** always include `n` (`("column", "size")` in `agg`) in a group summary, and do not draw firm conclusions from very small groups.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Five households used 10, 12, 13, 14 and 200 kWh of electricity last month. Which number is closer to what most of these households used?

- **A.** The mean (49.8 kWh)
- **B.** The median (13 kWh)
- **C.** Both are equally close
- **D.** Neither: only the mode can describe this data

<details><summary>Show answer</summary>

**Answer:** B. The median (13 kWh)

Four of the five values are between 10 and 14. The median, 13, is the middle value and sits among them. The single value 200 pulls the mean up to 49.8, far above every household except one. There is no single most frequent value here: every value appears once, so the mode does not help.

</details>

**Question 2.** What does this code print?

```python
import numpy as np
import pandas as pd
print(round(pd.Series([2, 4, 4, 6]).std(), 2), round(float(np.std([2, 4, 4, 6])), 2))
```

<details><summary>Show answer</summary>

**Answer:** `1.63 1.41`

Both start from the same squared distances from the mean 4: 4 + 0 + 0 + 4 = 8. pandas divides by n - 1 = 3 (the sample formula, ddof=1): the square root of 8 / 3 is about 1.63. NumPy divides by n = 4 (the population formula, ddof=0): the square root of 2 is about 1.41.

</details>

**Question 3.** A city's delivery times have an IQR of 15 minutes. What does that mean?

- **A.** Every delivery is within 15 minutes of the mean
- **B.** The middle half of the deliveries (from Q1 to Q3) spans 15 minutes
- **C.** The slowest delivery took 15 minutes longer than the fastest
- **D.** A typical delivery takes 15 minutes

<details><summary>Show answer</summary>

**Answer:** B. The middle half of the deliveries (from Q1 to Q3) spans 15 minutes

IQR = Q3 - Q1: a quarter of the deliveries are faster than Q1 and a quarter slower than Q3, so the middle 50 percent lie in a band 15 minutes wide. Max - min is the range, not the IQR. The IQR says nothing about the typical time itself; that is the median.

</details>

**Question 4.** A district's monthly rainfall is very skewed: most months are dry, and the monsoon months bring huge totals. Which pair of numbers summarises it best?

- **A.** Mean and standard deviation
- **B.** Median and IQR
- **C.** Mean and range
- **D.** Mode and standard deviation

<details><summary>Show answer</summary>

**Answer:** B. Median and IQR

The median and the IQR depend on the middle of the sorted values, so a few huge months barely move them. The mean and the standard deviation are pulled strongly by those months, and the range depends only on the two most extreme values.

</details>

**Question 5.** City A has a median delivery time of 32 minutes from 500 orders. City B has a median of 28 minutes from 6 orders. Which statement is justified?

- **A.** City B is faster than city A
- **B.** City B's median rests on only 6 orders, so it could change a lot with more data; report the group sizes and do not call B faster yet
- **C.** The medians are wrong because the groups have different sizes
- **D.** City A is faster because it has more orders

<details><summary>Show answer</summary>

**Answer:** B. City B's median rests on only 6 orders, so it could change a lot with more data; report the group sizes and do not call B faster yet

With 6 orders, one or two unusual deliveries can move the median a lot, so the 4-minute difference may not hold with more data. A per-group summary should always show the group size (n) next to the median.

</details>


## Go deeper
- [pandas getting started tutorials: How to calculate summary statistics](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html) -- pandas development team; free public documentation, no account needed. The page states no licence itself; the pandas source repository is BSD-3-Clause, so we only link to it. A short tutorial on `mean`, `median`, `describe`, `agg` and `groupby` with a different example dataset. Good for a second explanation of Steps 1, 5 and 8.
- [Python documentation: statistics -- Mathematical statistics functions](https://docs.python.org/3/library/statistics.html) -- Python Software Foundation; free public documentation, licensed under the PSF License Version 2. The standard library's own statistics functions (`mean`, `median`, `mode`, `quantiles`). Its `stdev` (sample, n - 1) and `pstdev` (population, n) show the same two formulas as Step 3. It is a reference page and goes beyond this lesson; the check cells in the notebook use it to compute their reference values.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
