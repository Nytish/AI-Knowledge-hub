---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M03-L04"
title: "Scaling and feature engineering"
module: "M03"
objectives:
  - "You will be able to standardise and min-max scale numeric columns with scikit-learn's StandardScaler and MinMaxScaler (fit, then transform), and verify the resulting means, standard deviations or ranges."
  - "You will be able to encode a categorical column as numbers with one-hot encoding (pd.get_dummies or OneHotEncoder) and explain why simply numbering categories can mislead a model."
  - "You will be able to create new features from existing columns (ratios, date parts, a log transform of a skewed column) and justify each one in a sentence."
duration_minutes: 80
difficulty: intermediate
prerequisites: ["M03-L01", "M02-L03"]
outcomes: ["OUT-M03-03"]
context_example: {region: india, description: "Flat rental listings in four Indian cities: area in square feet, number of bedrooms, floor, city, listing date and monthly rent in rupees; area and rent are on very different scales and rent is right-skewed."}
resources: ["RES-SKLEARN-PREPROCESSING", "RES-SKLEARN-SCALING-EXAMPLE"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Scaling and feature engineering

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m03-statistics-visualisation-ml-workflow/m03-l04-scaling-and-feature-engineering/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read). Prerequisites: M03-L01 (mean, standard deviation, skew) and M02-L03 (cleaning a table so that it has no missing values), plus pandas basics from M02.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces, and the figure is also described in words and printed as numbers, so the page is complete without the image. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only. This lesson needs libraries (NumPy, pandas, matplotlib and scikit-learn), so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account; the libraries are preinstalled), or download it and run it in Jupyter on your own computer (needs Python and those libraries). It runs on any CPU in a few seconds and downloads nothing.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to standardise and min-max scale numeric columns with scikit-learn's StandardScaler and MinMaxScaler (fit, then transform), and verify the resulting means, standard deviations or ranges.
2. You will be able to encode a categorical column as numbers with one-hot encoding (pd.get_dummies or OneHotEncoder) and explain why simply numbering categories can mislead a model.
3. You will be able to create new features from existing columns (ratios, date parts, a log transform of a skewed column) and justify each one in a sentence.

## Why it matters
A property website has 500 flat-rental listings in four cities. Each listing has an area in square feet (a few hundred to a few thousand), a number of bedrooms (1 to 5), a floor, a city, a listing date and a monthly rent in rupees (tens of thousands). (The listings and all their numbers are invented for this lesson; they say nothing about real rents.) The site wants to use this table for machine learning, for example to estimate rents or to find similar flats.

The table is not ready for that. The columns live on very different scales: area is counted in hundreds and rent in tens of thousands. The city is a word, which most models cannot use. The rent is mostly modest, with a few very expensive flats. And some useful facts are only hidden in the table, such as the rent per square foot or the month in which a flat was listed.

Getting the table into a form a model can use is called **preprocessing**, and inventing useful new columns is called **feature engineering**. (A *feature* is a column used as input to a model.) Good preprocessing can matter as much as the choice of model. This lesson trains no model; it prepares the data, and M03-L05 and M03-L06 show how to do that safely inside a workflow.

## Intuition first
**Why scale?** Many methods compare rows by a *distance*: the straight-line distance between two rows is found by subtracting each column, squaring, adding and taking the square root. If one column has numbers in the tens of thousands and another in single digits, the big column decides everything and the small one is ignored, only because of the unit it is counted in. Scaling puts every column on a comparable scale first:

- **Standardising** (z-scores) subtracts the column's mean and divides by its standard deviation: `(value - mean) / standard deviation`. The new column has mean 0 and standard deviation 1; a value of 2 now means "2 standard deviations above average".
- **Min-max scaling** subtracts the column's minimum and divides by its range: `(value - minimum) / (maximum - minimum)`. The new column runs from 0 (the smallest value) to 1 (the largest).

Scaling only shifts and stretches a column. It does not change the *shape* of the distribution, so a skewed column stays skewed, and an outlier stays an outlier (just in new units).

**Fit, then transform.** A scikit-learn scaler works in two steps. `fit` looks at the data and *learns numbers* (the mean and spread of each column). `transform` *applies* the learned numbers to produce the scaled values. The learned numbers are stored on the scaler, in attributes that end in an underscore (`mean_`, `scale_`).

![Flow chart: "Data you have" goes through "fit" into a box "Learned numbers: mean_ and scale_, one per column"; from that box "transform" produces "Scaled data". A second row shows "New rows later" going through "transform (same numbers)" to "Scaled new rows"; a dashed arrow from the learned-numbers box is labelled "reused, not relearned".](fit-transform.svg)

**Text description of the diagram.** In the top row three boxes are joined by arrows, left to right: "Data you have (rows)", an arrow labelled "fit", a darker box "Learned numbers: mean_ and scale_, one per column", an arrow labelled "transform", and a box "Scaled data (rows)". In the bottom row a box "New rows later (rows)" has a long arrow labelled "transform (same numbers)" to a box "Scaled new rows". A dashed arrow runs from the learned-numbers box down to this second arrow, labelled "reused, not relearned". The point: the numbers are learned once, from the data you have, and every later row is scaled with those same numbers.

**Categories are not amounts.** A column such as `city` holds words. If you replace Mumbai, Delhi, Bengaluru and Pune by 1, 2, 3 and 4, a model sees an *order* and *distances* that do not exist. **One-hot encoding** instead makes one 0/1 column per category, with a 1 in the column of the row's own category:

```text
city        city_Delhi  city_Mumbai  city_Pune
Delhi            1           0           0
Pune             0           0           1
Mumbai           0           1           0
```
(This small picture uses three cities; the worked example does it with real code.) No city is "bigger" than another, and every row has exactly one 1.

**New features.** The columns you have are not always the ones that matter. A *ratio* of two columns (price divided by area) can express "value for money". A *date part* (hour, weekday, month) lets a model see patterns such as weekends. A *log* of a heavily skewed column (rent, price, income) pulls the long tail in, so that big values do not dominate. Each new feature should have a reason you can say in one sentence.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed (scikit-learn 1.9.1, pandas 3.1.1, numpy 2.5.5). To avoid giving away the exercises, the worked example uses a different table, `cars` (300 invented used-car listings), while the exercises use `rentals`.

### Step 0 -- the data
The first cell imports the libraries and builds both tables with fixed seeds: `rentals` (500 rows; seed 55) and `cars` (300 rows; seed 56). `cars` has `age_years`, `km_driven`, `fuel` and `price` in rupees. Nothing is downloaded.

```text
scikit-learn 1.9.1 | pandas 3.1.1 | numpy 2.5.5
rentals: (500, 6)  cars: (300, 4)
```

### Step 1 -- is a distance fair?
Three cars, written as `[age in years, kilometres driven]`. Car B is 8 years older than A but has driven only 1000 km more; car C is as old as A and has driven 20000 km more. Which of B and C is more similar to A? (`.to_numpy()` turns a DataFrame into a plain array, and the `distance` function is the straight-line distance described above.)

```python
trio = pd.DataFrame([[2, 20000], [10, 21000], [2, 40000]], columns=["age_years", "km_driven"],
                    index=["car A", "car B", "car C"])
print(trio)

def distance(p, q):
    return float(np.sqrt(((p - q) ** 2).sum()))     # straight-line distance between two rows

a, b, c = trio.to_numpy()
print("A to B (8 years older, 1000 km more):", round(distance(a, b), 1))
print("A to C (same age, 20000 km more):    ", round(distance(a, c), 1))
```

```text
       age_years  km_driven
car A          2      20000
car B         10      21000
car C          2      40000
A to B (8 years older, 1000 km more): 1000.0
A to C (same age, 20000 km more):     20000.0
```

By this distance, car B is 20 times closer to A than car C, although it is 8 years older. The distance is almost entirely kilometres, because the kilometre numbers are huge compared with years. That is the unfair part, and scaling fixes it.

### Step 2 -- look at the scales
`agg` (M02) computes several summaries at once:

```python
print(cars.head(4))
print()
print(cars[["age_years", "km_driven"]].agg(["mean", "std", "min", "max"]).round(1))
```

```text
   age_years  km_driven      fuel   price
0          5      47900    diesel  409000
1          9     110700    petrol  485000
2          5      74600  electric  591000
3          1      13400    petrol  431000

      age_years  km_driven
mean        6.6    73804.7
std         3.3    45585.7
min         1.0     5900.0
max        12.0   227100.0
```

Age runs from 1 to 12 with a standard deviation of 3.3; kilometres run from 5900 to 227100 with a standard deviation of about 45600. The two columns differ by a factor of more than ten thousand.

### Step 3 -- StandardScaler: fit, then transform
`StandardScaler()` creates the scaler. `scaler.fit(features)` learns the mean and spread of each column and stores them in `mean_` and `scale_`. `scaler.transform(features)` applies them and returns a NumPy array (not a DataFrame), which we wrap in a DataFrame to read it. The last line repeats the arithmetic by hand for the first row.

```python
features = cars[["age_years", "km_driven"]]

scaler = StandardScaler()
scaler.fit(features)                       # fit: LEARN the mean and the spread of each column
print("mean_ :", scaler.mean_.round(1).tolist())
print("scale_:", scaler.scale_.round(1).tolist())

scaled = scaler.transform(features)        # transform: APPLY them: (value - mean) / scale
print("type and shape:", type(scaled).__name__, scaled.shape)
scaled_df = pd.DataFrame(scaled, columns=features.columns)
print(scaled_df.agg(["mean", "std", "min", "max"]).round(2) + 0.0)     # + 0.0 turns -0.00 into 0.00

first = features.iloc[0].to_numpy()
print("by hand, first row:", ((first - scaler.mean_) / scaler.scale_).round(3), "| scaler:", scaled[0].round(3))
```

```text
mean_ : [6.6, 73804.7]
scale_: [3.3, 45509.7]
type and shape: ndarray (300, 2)
      age_years  km_driven
mean       0.00       0.00
std        1.00       1.00
min       -1.72      -1.49
max        1.63       3.37
by hand, first row: [-0.501 -0.569] | scaler: [-0.501 -0.569]
```

After the transform both columns have mean 0 and standard deviation 1 (the printed means are 0 up to rounding), and the by-hand calculation matches the scaler. Look at `scale_` for kilometres: 45509.7, while pandas gave a standard deviation of 45585.7 above. The scaler divides by the *population* standard deviation (it divides by n, the number of rows) while pandas' `.std()` divides by n - 1, the sample version of M03-L01. That is why the pandas column shows "1.00" only after rounding, whereas NumPy's `.std()` of the scaled column is 1 (up to tiny rounding errors).

### Step 4 -- the same three cars, on equal footing
Now the same cars are transformed with the **same fitted scaler** and compared again:

```python
trio_scaled = scaler.transform(trio)
a2, b2, c2 = trio_scaled
print(pd.DataFrame(trio_scaled, columns=trio.columns, index=trio.index).round(2))
print("A to B:", round(distance(a2, b2), 2))
print("A to C:", round(distance(a2, c2), 2))
```

```text
       age_years  km_driven
car A      -1.41      -1.18
car B       1.02      -1.16
car C      -1.41      -0.74
A to B: 2.43
A to C: 0.44
```

After scaling, B is far from A (2.43) because it is much older, and C is close (0.44), because 20000 km is a small difference compared with the usual spread of kilometres (about 45500 km). Age and distance now both count. Whether this is the right answer for a particular model is a separate question, but it is no longer an accident of units.

### Step 5 -- MinMaxScaler
`MinMaxScaler` has the same two steps. It learns the minimum and maximum of each column (`data_min_`, `data_max_`) and maps them to 0 and 1.

```python
mm = MinMaxScaler()
mm_scaled = pd.DataFrame(mm.fit_transform(features), columns=features.columns)
print("data_min_:", mm.data_min_.tolist(), "| data_max_:", mm.data_max_.tolist())
print(mm_scaled.agg(["mean", "std", "min", "max"]).round(2))
```

```text
data_min_: [1.0, 5900.0] | data_max_: [12.0, 227100.0]
      age_years  km_driven
mean       0.51       0.31
std        0.30       0.21
min        0.00       0.00
max        1.00       1.00
```

Both columns now run from exactly 0 to 1. One extreme value (here one car with 227100 km) decides the maximum and so squeezes everything else; standardising is less sensitive to that, but neither removes the outlier.

### Step 6 -- fit once, then only transform
New cars must be scaled with the numbers learned from the data we already have. The wrong shortcut is to call `fit_transform` on every new batch: it learns new numbers from that batch alone.

```python
new_car = pd.DataFrame([[4, 50000]], columns=features.columns)
print("fitted once, then transform:", scaler.transform(new_car).round(2))
print("fit_transform on the new batch alone:", StandardScaler().fit_transform(new_car))
```

```text
fitted once, then transform: [[-0.81 -0.52]]
fit_transform on the new batch alone: [[0. 0.]]
```

With one new car, the second line shows the problem in the extreme: the car is compared only with itself, so every value becomes 0. A new batch would get its own mean and spread, so the same car would get different numbers from batch to batch. **Fit once on the data you have, then reuse the fitted scaler.** M03-L05 shows why this matters even more when you split data into training and test parts.

### Step 7 -- scaling changes the numbers, not the shape
Two histograms of the kilometres, before and after standardising, and the skew (pandas `.skew()`: one number for the lopsidedness that M03-L01 described in words; about 0 for a symmetric column, positive for a long right tail) of both:

```python
fig, axes = plt.subplots(1, 2, figsize=(8, 3.2))
axes[0].hist(cars["km_driven"], bins=20, color="#0072B2", edgecolor="black")
axes[0].set_title("Before: kilometres driven")
axes[0].set_xlabel("km")
axes[1].hist(scaled_df["km_driven"], bins=20, color="#E69F00", edgecolor="black")
axes[1].set_title("After StandardScaler")
axes[1].set_xlabel("standardised value (no unit)")
for ax in axes:
    ax.set_ylabel("Number of cars")
fig.tight_layout()
plt.show()

print("skew before:", round(cars["km_driven"].skew(), 3), "| skew after:", round(scaled_df["km_driven"].skew(), 3))
print("largest value before:", cars["km_driven"].max(), "-> after:", round(scaled_df["km_driven"].max(), 2))
```

![Two histograms of the kilometres driven by 300 cars, side by side. Both have the same shape: a hump between about 10000 and 100000 km (standardised values about -1.4 to 0.6) and a long tail to the right ending at 227100 km (standardised value 3.37). Only the numbers on the x-axis differ.](scaling-before-after.png)

```text
skew before: 0.644 | skew after: 0.644
largest value before: 227100 -> after: 3.37
```

**Text description of the figure.** Two histograms with 20 bars each. Left, "Before: kilometres driven", blue: the x-axis runs from about 0 to 230000 km; the bars rise to about 32 cars near 20000 to 30000 km, stay between about 20 and 30 cars up to 100000 km, then fall away to a single car near 227100. Right, "After StandardScaler", orange: the bars have exactly the same heights in the same order; only the x-axis differs, running from about -1.5 to 3.4 with no unit. The printed skew is 0.644 both before and after, and the largest value 227100 became 3.37: still the same outlier, in new units.

### Step 8 -- numbering categories is misleading
Fuel types can be numbered 0, 1, 2. A model would then read "electric" as twice "diesel", and the gap petrol to electric as bigger than petrol to diesel:

```python
codes = cars["fuel"].map({"petrol": 0, "diesel": 1, "electric": 2})
print(pd.DataFrame({"fuel": cars["fuel"], "number": codes}).drop_duplicates().sort_values("number").to_string(index=False))
print("petrol and diesel differ by", abs(0 - 1), "; petrol and electric by", abs(0 - 2))
```

```text
    fuel  number
  petrol       0
  diesel       1
electric       2
petrol and diesel differ by 1 ; petrol and electric by 2
```

### Step 9 -- one-hot encoding with pandas and with OneHotEncoder
`pd.get_dummies(df, columns=[...], dtype=int)` replaces the named column by one 0/1 column per category (`dtype=int` makes them whole numbers; without it, newer pandas versions give True/False). Here are 5 cars before and after:

```python
small = cars[["age_years", "fuel"]].head(5)
print(small)
print()
print(pd.get_dummies(small, columns=["fuel"], dtype=int))
```

```text
   age_years      fuel
0          5    diesel
1          9    petrol
2          5  electric
3          1    petrol
4         12    petrol

   age_years  fuel_diesel  fuel_electric  fuel_petrol
0          5            1              0            0
1          9            0              0            1
2          5            0              1            0
3          1            0              0            1
4         12            0              0            1
```

Each row has exactly one 1 among the three `fuel_` columns. scikit-learn's `OneHotEncoder` does the same with the fit/transform pattern: it *learns* the categories from the data it is fitted on. With `handle_unknown="ignore"`, a category it has never seen (here "hybrid") becomes a row of zeros instead of an error, and `get_feature_names_out()` gives the column names. (`sparse_output=False` asks for an ordinary array.)

```python
enc = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
enc.fit(cars[["fuel"]])
print("categories learned:", enc.categories_[0].tolist())
print("columns:", enc.get_feature_names_out().tolist())
new_fuels = pd.DataFrame({"fuel": ["diesel", "hybrid"]})
print(enc.transform(new_fuels))
```

```text
categories learned: ['diesel', 'electric', 'petrol']
columns: ['fuel_diesel', 'fuel_electric', 'fuel_petrol']
[[1. 0. 0.]
 [0. 0. 0.]]
```

The first output row is "diesel" (1 in the first column), the second is the unseen "hybrid" (all zeros). Dropping one of the columns is possible, because it can be worked out from the others, but we keep all of them here. A column with very many categories (hundreds of postcodes) would create very many columns, most of them zeros; that is a reason to think before one-hot encoding such a column.

### Step 10 -- new features: a ratio, date parts and a log
**A ratio.** Kilometres per year of age says how intensively a car is used. We work on a copy so that the original table stays unchanged. (Division is safe here because every age is at least 1; always check for zeros before dividing.)

```python
cars_new = cars.copy()                                      # work on a copy; keep the original unchanged
cars_new["km_per_year"] = (cars_new["km_driven"] / cars_new["age_years"]).round(0)
print(cars_new[["age_years", "km_driven", "km_per_year"]].head(4))
```

```text
   age_years  km_driven  km_per_year
0          5      47900       9580.0
1          9     110700      12300.0
2          5      74600      14920.0
3          1      13400      13400.0
```

**Date parts.** A timestamp is one column, but the hour or the weekday is often what matters. A different small table, four invented smart-meter readings, shows how pandas takes a datetime column apart with the `.dt` accessor (see the pandas documentation for all the parts it offers):

```python
meter = pd.DataFrame({"time": pd.to_datetime(["2025-03-03 07:30", "2025-03-03 19:45",
                                            "2025-03-08 12:00", "2025-03-09 23:10"]),
                      "kwh": [0.4, 1.8, 0.9, 0.2]})
meter["hour"] = meter["time"].dt.hour
meter["weekday"] = meter["time"].dt.day_of_week         # Monday = 0 ... Sunday = 6
meter["is_weekend"] = meter["weekday"] >= 5
print(meter)
```

```text
                 time  kwh  hour  weekday  is_weekend
0 2025-03-03 07:30:00  0.4     7        0       False
1 2025-03-03 19:45:00  1.8    19        0       False
2 2025-03-08 12:00:00  0.9    12        5        True
3 2025-03-09 23:10:00  0.2    23        6        True
```

**A log.** The price is right-skewed: many ordinary prices and a few very high ones. The logarithm turns multiplying into adding, so equal *ratios* become equal steps and the long tail shrinks. `np.log1p(x)` is `log(1 + x)`: it also works for 0, where `np.log(0)` is minus infinity. (`np.log` needs positive values; check first.)

```python
print("skew of price:        ", round(cars["price"].skew(), 2))
log_price = np.log1p(cars["price"])                      # log(1 + price): also safe for 0
print("skew of log1p(price): ", round(log_price.skew(), 2))
print("price from", cars["price"].min(), "to", cars["price"].max(), "-> log1p from", round(log_price.min(), 2), "to", round(log_price.max(), 2))
with np.errstate(divide="ignore"):                        # silence the divide-by-zero warning for this demo
    print("np.log(0) =", np.log(0.0), "| np.log1p(0) =", np.log1p(0.0))
```

```text
skew of price:         1.51
skew of log1p(price):  -0.02
price from 96000 to 1883000 -> log1p from 11.47 to 14.45
np.log(0) = -inf | np.log1p(0) = 0.0
```

The skew fell from 1.51 to -0.02, almost symmetric. Justify each feature in one sentence: `km_per_year` shows how hard a car was used, `weekday` and `is_weekend` let a model see weekly rhythms, and `log1p(price)` stops a few expensive cars from dominating.

## Exercises
Do these in the notebook (option 3 above): the in-browser runner is not available for this lesson. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: run the setup cell (the first code cell) and your own cell first. When your answer is right, the check prints `Correct!`.

### Warm-up
**Standardise area and rent.** The starter gives you `X`, the columns `area_sqft` and `rent` of the `rentals` table. Create a `StandardScaler` called `scaler` and use it to produce `scaled`: the standardised values of both columns, as the NumPy array the scaler returns (500 rows, 2 columns). The check tests the type and shape, that each column has mean 0 and standard deviation 1, and that `scaler.mean_` holds the column means of `X`. If you standardise with your own formula instead of the scaler, the check tells you.

### Practice
**One-hot encode the city.**

1. Make `city_dummies`: one 0/1 column per city of `rentals`, named `city_<name>`, as whole numbers.
2. Make `rental_encoded`: the four numeric columns (the starter gives them as `numeric`) and the four city columns side by side, with no text column left.

Before you check, answer in a comment: why is `city_dummies` better than numbering the cities 1 to 4? (Look back at Step 8.) The check tests the column names, the whole-number type, that every row of the four city columns adds up to 1, the table width, that the numeric values are unchanged and that each 1 sits in its own city's column.

### Challenge
**A feature-adding function.** Complete `add_features(df)`. It must return a **new** frame (the table you pass in must stay unchanged) that has all the original columns plus four new ones:

- `rent_per_sqft`: the rent divided by the area,
- `listing_month`: the month number (1 to 12) of the `listed` date,
- `is_ground_floor`: True where the floor is 0, otherwise False,
- `log_rent`: the natural logarithm of the rent.

In a comment, justify each feature in one sentence: why would an analyst or a model want it? The check calls your function on a small table of its own and tests the names, the dtypes, the values, that `log_rent` is less skewed than `rent` for all 500 listings, and that no input table was modified.

## Common mistakes

### Expecting scaling to remove outliers or fix skew
**What happens:** after `StandardScaler` a column still has a long tail and a huge maximum, and you wonder whether the scaler failed. **Why:** scaling shifts and stretches; the shape is unchanged (Step 7, same skew before and after). **Fix:** use scaling to put columns on comparable scales, and treat skew and outliers separately: a log transform for skew, and a decision (M03-L01, Step 7 there) for outliers.

### Calling `fit_transform` on every new batch
**What happens:** the same car gets different scaled values depending on which batch it arrives in, and a single new row becomes all zeros (Step 6). **Why:** `fit_transform` learns new numbers each time. **Fix:** fit once on the data you have, then call `transform` only. M03-L05 explains the full reason (data leakage).

### Numbering categories 1, 2, 3...
**What happens:** a model treats Pune (4) as "more" than Mumbai (1) and finds patterns in an order that does not exist. **Why:** most models read numbers as amounts. **Fix:** one-hot encode unordered categories (Step 9). Only categories with a real order, such as "small, medium, large", can sensibly be numbered, and even then you should say so.

### Thinking more features is always better
**What happens:** you one-hot encode a column with hundreds of categories, or add five copies of the same information, and the table becomes wide and mostly zeros. **Why:** each column adds noise and cost, and columns that repeat each other add nothing. **Fix:** add a feature only when you can justify it in a sentence, and think twice about columns with very many categories.

### Taking a log of zero or negative values
**What happens:** `np.log` gives `-inf` or `nan` and a warning, and later steps fail or silently misbehave. **Why:** the logarithm is only defined for positive numbers. **Fix:** check the minimum of the column first; for values that can be 0 use `np.log1p`, and for negative values a log is the wrong tool.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** After `StandardScaler` has been fitted and applied to a column, what are the mean and the standard deviation of that column?

- **A.** Mean 1 and standard deviation 0
- **B.** Mean 0 and standard deviation 1
- **C.** Minimum 0 and maximum 1
- **D.** They stay the same; only the order of the values changes

<details><summary>Show answer</summary>

**Answer:** B. Mean 0 and standard deviation 1

StandardScaler subtracts the column's mean and divides by its standard deviation, so the new column has mean 0 and standard deviation 1. Minimum 0 and maximum 1 is what MinMaxScaler produces.

</details>

**Question 2.** What does this code print?

```python
from sklearn.preprocessing import MinMaxScaler
print(MinMaxScaler().fit_transform([[10], [20], [30]]).ravel().tolist())
```

<details><summary>Show answer</summary>

**Answer:** `[0.0, 0.5, 1.0]`

MinMaxScaler maps the smallest value to 0 and the largest to 1: (value - 10) / (30 - 10) gives 0.0, 0.5 and 1.0. (`.ravel().tolist()` only turns the 3 x 1 array into a plain list for printing.)

</details>

**Question 3.** A column `city` is replaced by the numbers 1 (Mumbai), 2 (Delhi), 3 (Bengaluru) and 4 (Pune). Why can that mislead many models?

- **A.** The numbers take too much memory
- **B.** The numbers create a false order and false distances: Pune looks four times Mumbai and Bengaluru looks halfway between Delhi and Pune
- **C.** Models cannot read numbers that are whole
- **D.** Nothing; numbering categories is always harmless

<details><summary>Show answer</summary>

**Answer:** B. The numbers create a false order and false distances: Pune looks four times Mumbai and Bengaluru looks halfway between Delhi and Pune

Many models treat a number as an amount, so they read 4 as 'more than' 1 and the gap between 1 and 3 as bigger than between 1 and 2, although the cities have no order. One-hot encoding gives each city its own 0/1 column, so no order is implied.

</details>

**Question 4.** How many columns does one-hot encoding (without dropping any) create for a column with 4 different categories?

- **A.** 1
- **B.** 3
- **C.** 4
- **D.** 16

<details><summary>Show answer</summary>

**Answer:** C. 4

One new 0/1 column per category, so 4. In each row exactly one of the four columns is 1. (Dropping one column is possible, because it can be worked out from the others, but it is not the default.)

</details>

**Question 5.** A company wants a number that tells how good value a rental listing is. Which new feature, made from existing columns, fits best?

- **A.** rent multiplied by area
- **B.** rent divided by area (rent per square foot)
- **C.** the listing's row number
- **D.** area minus floor

<details><summary>Show answer</summary>

**Answer:** B. rent divided by area (rent per square foot)

A ratio such as rent per square foot compares price with what you get for it, so a cheap large flat and an expensive small flat can be compared. Rent times area grows with both, the row number means nothing, and area minus floor mixes unrelated quantities.

</details>


## Go deeper
- [scikit-learn User Guide: Preprocessing data](https://scikit-learn.org/stable/modules/preprocessing.html) -- scikit-learn developers; free public documentation, no account needed; scikit-learn is BSD-3-Clause licensed and we only link to this page. The reference for `StandardScaler`, `MinMaxScaler`, `OneHotEncoder` and other preprocessing tools, with more options than this lesson (for example other scalers and other encoders). It goes further than this lesson; read the sections on standardisation and on encoding categorical features.
- [scikit-learn examples: Importance of Feature Scaling](https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html) -- scikit-learn developers; free public documentation. An example that shows what scaling does to models (nearest neighbours and PCA), which we meet later in the course; optional further reading, so do not worry if some words are new.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
