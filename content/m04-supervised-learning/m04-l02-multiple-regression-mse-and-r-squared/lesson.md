---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M04-L02"
title: "Multiple regression, MSE and R-squared"
module: "M04"
objectives:
  - "You will be able to fit a regression with several features and interpret each coefficient as the change in prediction when that feature rises by one unit and the others stay fixed."
  - "You will be able to compute MSE, RMSE and R-squared by hand with numpy and match scikit-learn's mean_squared_error and r2_score."
  - "You will be able to compare two regression models on the same test split and explain why test R-squared, not training R-squared, decides, and what an R-squared near 0 or below 0 means."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M04-L01"]
outcomes: ["OUT-M04-01", "OUT-M04-02"]
context_example: {region: india, description: "Flat prices from area, number of bedrooms and distance to the nearest metro station (synthetic), extending the M04-L01 example."}
resources: ["RES-SKLEARN-LINEAR-MODELS", "RES-SKLEARN-MODEL-EVALUATION"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Multiple regression, MSE and R-squared

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m04-supervised-learning/m04-l02-multiple-regression-mse-and-r-squared/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M04-L01 (a fitted line, residuals, fit and predict). Recommended first: M03-L05 and M03-L06 (splits and pipelines), M03-L04 (scaling).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python. This lesson needs libraries (NumPy, pandas, matplotlib and scikit-learn), so the runner is **not available** here: use option 3.
3. **Run the full notebook (needed to do the exercises).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python with NumPy, pandas, matplotlib and scikit-learn installed).

Reading works on a phone. Running and typing the exercises is easier on a laptop or desktop computer.

### How a notebook works
A notebook is a page made of *cells*. A *code cell* contains Python code. To run it, click inside it and press *Shift + Enter* (or the Run button next to it). The result appears in the *output area* directly below the cell. Run the cells in order, from top to bottom, because later cells use names created in earlier ones. If things get confusing, restart and run everything again from the top: in Colab use the *Runtime* menu; in Jupyter (free notebook software you install on your own computer) use the *Kernel* menu.

## Learning goals
By the end of this lesson:
1. You will be able to fit a regression with several features and interpret each coefficient as the change in prediction when that feature rises by one unit and the others stay fixed.
2. You will be able to compute MSE, RMSE and R-squared by hand with numpy and match scikit-learn's mean_squared_error and r2_score.
3. You will be able to compare two regression models on the same test split and explain why test R-squared, not training R-squared, decides, and what an R-squared near 0 or below 0 means.

## Why it matters
Two flats have the same area, but one is 2 km from a metro station and the other is 6 km away. In M04-L01 the model knew only the area, so it gave both flats the same price. A real buyer knows that distance matters too. To predict better we give the model **several features** at once: area, number of bedrooms and distance to the metro.

Once a model has several features, two questions come up. What does each feature's number in the model mean? And how do we tell, with one number, whether this model is better than another? This lesson answers both. The scoring numbers (MSE, RMSE and R-squared) are also needed in M04-L03, where a computer improves a model step by step by making the MSE smaller.

## Intuition first
Imagine you could pick two flats that are identical in every way except one feature, say distance to the metro. If the cheaper one is always the one farther away, you can read off how much the extra distance is worth. A regression with several features does this comparison for us: each feature gets its own number, a **coefficient**, which says *how much the predicted price changes when this feature goes up by one unit while all the other features stay the same*.

To judge a whole model we need one score. Think of the model's misses (residuals) on test flats. Square each one so that big misses count extra, and average them: that is the **MSE**. The square root of that is the **RMSE**, a "typical miss" in lakh. A third score, **R-squared**, answers a different question: how much better is the model than the laziest possible one, which always predicts the average price? R-squared of 1 means no misses; 0 means no better than the lazy model.

![Two flats with identical area and bedrooms, one 2 km and one 6 km from the metro; the price difference is the metro coefficient times 4 km.](two-flats.svg)

**Text description of the diagram.** Two boxes sit side by side. Flat A has an area of 900 square feet, 2 bedrooms and is 2 km from the metro. Flat B has the same area and bedrooms and is 6 km from the metro. An arrow from A to B is labelled "only metro distance: +4 km". Under the boxes: the price difference B minus A equals the metro coefficient times 4 km. A last sentence says that each coefficient answers: how much does the prediction change when this one feature rises by 1 unit and all the others stay the same?

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed; the data is made up by code with a fixed seed, so you get exactly these numbers.

### Setup (first notebook cell)
The notebook's first cell loads the libraries and defines the helper that makes the made-up flats. Readers of this page need it to follow the steps below:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

def make_flats3(seed, n, base, per_sqft, per_bedroom, per_km, noise):
    """Made-up flats. price = base + per_sqft*area + per_bedroom*bedrooms + per_km*metro_km + noise (lakh rupees)."""
    rng = np.random.default_rng(seed)
    area = rng.uniform(400, 1800, n)
    bedrooms = rng.integers(1, 5, n)
    metro = rng.uniform(0.2, 10, n)
    price = base + per_sqft * area + per_bedroom * bedrooms + per_km * metro + rng.normal(0, noise, n)
    return pd.DataFrame({"area_sqft": area, "bedrooms": bedrooms, "metro_km": metro, "price_lakh": price})

features = ["area_sqft", "bedrooms", "metro_km"]
```

### Step 1 -- make flats with three features
As in M04-L01 the flats are made up by code, so we know the recipe that made them and can compare the fitted numbers with it. This is a different city from the exercises. The price is a base of 8 lakh, plus 0.07 lakh per square foot, plus 5 lakh per bedroom, minus 3 lakh per kilometre from the metro station, plus random noise. One row per flat; `bedrooms` is a whole number from 1 to 4.

```python
flats = make_flats3(seed=5, n=150, base=8, per_sqft=0.07, per_bedroom=5, per_km=-3, noise=9)
print(flats.head(4).round(1))
```

```text
   area_sqft  bedrooms  metro_km  price_lakh
0     1527.0         1       4.0       107.5
1     1531.1         3       9.5        79.3
2     1121.5         2       3.9        60.6
3      800.1         3       8.8        55.6
```

### Step 2 -- fit and read the coefficients
With several features the model is still a straight rule, now with one slope for each feature. Each slope is called a **coefficient**. We split, fit, and put each fitted coefficient next to the number from the recipe. (The recipe is only known because we made the data; with real flats you would never see it.)

```python
X = flats[features]
y = flats["price_lakh"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)

model = LinearRegression().fit(X_train, y_train)
true_values = [0.07, 5, -3]
table = pd.DataFrame({"fitted": model.coef_, "recipe": true_values}, index=features)
print(table.round(3))
print("intercept:", round(model.intercept_, 2), "(recipe base: 8)")
```

```text
           fitted  recipe
area_sqft   0.071    0.07
bedrooms    6.012    5.00
metro_km   -3.311   -3.00
intercept: 6.48 (recipe base: 8)
```

The fitted numbers are close to the recipe but not equal: the noise and a limited number of flats blur them. With more flats, they would get closer.

### Step 3 -- what a coefficient means: "holding the others fixed"
Take two imaginary flats that have the same area and the same number of bedrooms, and differ only in the distance to the metro: 2 km and 6 km. Ask the model for both prices. Because everything else is identical, the difference in the predictions is exactly the metro coefficient times the 4 km difference.

```python
flat_a = pd.DataFrame({"area_sqft": [900], "bedrooms": [2], "metro_km": [2]})
flat_b = pd.DataFrame({"area_sqft": [900], "bedrooms": [2], "metro_km": [6]})
price_a = model.predict(flat_a)[0]
price_b = model.predict(flat_b)[0]
print(f"flat A: {price_a:.1f} lakh, flat B: {price_b:.1f} lakh")
print(f"B - A = {price_b - price_a:.2f} lakh; metro coefficient x 4 = {model.coef_[2] * 4:.2f} lakh")
```

```text
flat A: 75.6 lakh, flat B: 62.4 lakh
B - A = -13.25 lakh; metro coefficient x 4 = -13.25 lakh
```

So a coefficient is **the change in the prediction when that feature rises by one unit and the other features stay fixed**. The words "stay fixed" matter: it is not the total effect of the feature in real life, where a flat nearer the metro may also be smaller or older.

### Step 4 -- one number for many residuals: MSE, RMSE and R-squared
A residual measures one flat. To judge a model we want one number for all flats. In words:

- **MSE** (mean squared error) is the *average squared miss*: square every residual, then average. Squaring makes every miss positive and makes big misses count much more.
- **RMSE** (root mean squared error) is the square root of the MSE. It is back in the units of the price (lakh), so it reads as "a typical miss is about this big".
- **R-squared** (written R2) is the *share of the variation in prices that the model explains* (this reading is exact for a least-squares model on its own training data; on new data R2 can even be negative, see Step 6). It compares your squared misses with the squared misses of the laziest possible model, which always predicts the average price. R2 = 1 - (your squared misses) / (the lazy model's squared misses). R2 = 1 means perfect, R2 = 0 means no better than always guessing the average.

Here they are by hand on four flats, then checked against scikit-learn's functions.

```python
y_true = np.array([60.0, 75.0, 90.0, 50.0])      # actual prices (lakh)
y_hat = np.array([64.0, 70.0, 91.0, 52.0])       # predicted prices (lakh)

errors = y_true - y_hat                          # residuals
sse = np.sum(errors ** 2)                        # sum of squared misses
mse_hand = np.mean(errors ** 2)
rmse_hand = np.sqrt(mse_hand)
sst = np.sum((y_true - y_true.mean()) ** 2)      # squared misses of "always guess the average"
print(f"SSE = {sse:.1f}   MSE = {mse_hand:.3f}   RMSE = {rmse_hand:.3f}   SST = {sst:.2f}")
print(f"scikit-learn: MSE = {mean_squared_error(y_true, y_hat):.3f}   RMSE = {mean_squared_error(y_true, y_hat) ** 0.5:.3f}   R2 = {r2_score(y_true, y_hat):.3f}")
```

```text
SSE = 46.0   MSE = 11.500   RMSE = 3.391   SST = 918.75
scikit-learn: MSE = 11.500   RMSE = 3.391   R2 = 0.950
```

Your arithmetic and the library agree on MSE and RMSE. For R2, the arithmetic is 1 - SSE/SST = 1 - 46.0 / 918.75 = 0.950, the same as scikit-learn's R2. MSE is in **squared** lakh (a price of 60 lakh squared is "3,600 square lakh", which is hard to picture), while RMSE is in lakh. In symbols, with n flats, actual prices y and predictions p: MSE = (1/n) * sum of (y - p)^2, RMSE = sqrt(MSE), and R2 = 1 - SSE/SST, where SSE is the sum of the squared misses and SST is the sum of the squared gaps between each price and the average price.

### Step 5 -- score the model on the test flats
Now the real flats. Training scores say how well the model fits flats it has seen; test scores say how it does on new ones.

```python
pred_test = model.predict(X_test)
mse_test = mean_squared_error(y_test, pred_test)
print(f"test  MSE  = {mse_test:7.2f}  (lakh squared)")
print(f"test  RMSE = {mse_test ** 0.5:7.2f}  (lakh)")
print(f"test  R2   = {r2_score(y_test, pred_test):7.3f}")
print(f"train R2   = {model.score(X_train, y_train):7.3f}")
```

```text
test  MSE  =   92.78  (lakh squared)
test  RMSE =    9.63  (lakh)
test  R2   =   0.897
train R2   =   0.936
```

The test RMSE of about 9.6 lakh says a typical miss is that many lakh. The test R2 of 0.90 says the three features explain roughly that share of the variation in prices of flats the model has not seen.

### Step 6 -- R-squared can be zero or negative
Is R2 always between 0 and 1? Not on test data. A model that is *worse* than always guessing the average gets a **negative** R2. Two examples on the test flats: the lazy model (always the *training* average price), and a silly model that thinks bigger flats are cheaper.

```python
lazy_pred = np.full(len(y_test), y_train.mean())
silly_pred = 150 - 0.05 * X_test["area_sqft"]
print(f"always the training average: R2 = {r2_score(y_test, lazy_pred):7.3f}")
print(f"silly 'bigger is cheaper':   R2 = {r2_score(y_test, silly_pred):7.3f}")
```

```text
always the training average: R2 =  -0.062
silly 'bigger is cheaper':   R2 =  -1.512
```

The lazy model scores about 0 (a little below, because the test flats do not have exactly the training average). The silly model scores far below 0. So an R2 near 0 means "no better than guessing the average", and an R2 below 0 means "worse than guessing the average".

### Step 7 -- more features always raise the training score
Add twenty columns of pure random numbers to the features. They have nothing to do with the price. Compare the scores before and after, on the training flats and on the test flats.

```python
rng = np.random.default_rng(1)
junk_train = pd.DataFrame(rng.normal(size=(len(X_train), 20)), columns=[f"junk{i}" for i in range(20)], index=X_train.index)
junk_test = pd.DataFrame(rng.normal(size=(len(X_test), 20)), columns=junk_train.columns, index=X_test.index)
X_train_big = pd.concat([X_train, junk_train], axis=1)
X_test_big = pd.concat([X_test, junk_test], axis=1)

big = LinearRegression().fit(X_train_big, y_train)
print(f"train R2: {model.score(X_train, y_train):.4f} -> {big.score(X_train_big, y_train):.4f}   (3 features -> 3 + 20 random ones)")
print(f"test  R2: {model.score(X_test, y_test):.4f} -> {big.score(X_test_big, y_test):.4f}")
```

```text
train R2: 0.9364 -> 0.9490   (3 features -> 3 + 20 random ones)
test  R2: 0.8974 -> 0.8730
```

The training R2 went up (it never goes down when you add a feature, even a useless one: the model gets more freedom to fit the noise in the training flats). The test R2 went down in this run: the extra columns only helped the model fit noise in the training flats. That is why **test R2 decides**: it measures flats the model could not have memorised. (There is an "adjusted R2" that tries to correct the training score for the number of features; we do not use it here.)

### Step 8 -- bigger coefficient does not mean more important
The area coefficient looks tiny next to the bedroom coefficient. But the two have different units (lakh per square foot, lakh per bedroom), so their sizes cannot be compared directly. One fair comparison: how much does the prediction move when a feature changes by its *typical spread* (its standard deviation)?

```python
spread = X_train.std()
effect = pd.Series(model.coef_, index=features) * spread
print(pd.DataFrame({"coef": model.coef_, "typical spread": spread.values, "coef x spread (lakh)": effect.values}, index=features).round(2))
```

```text
           coef  typical spread  coef x spread (lakh)
area_sqft  0.07          420.57                 29.78
bedrooms   6.01            1.06                  6.36
metro_km  -3.31            2.88                 -9.54
```

Now the three numbers are in the same unit (lakh) and can be compared: area moves the price most, then metro distance, then bedrooms.

## Exercises
Do these in the notebook (option 3 above): the exercises need the libraries, so they do not run in the in-browser runner. Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, or it stopped with an error before it finished. When your answer is right, the check prints `Correct!`.

### Warm-up
**MSE, RMSE and R-squared by hand.** Five flats have actual prices `y_true` and predictions `y_pred` (in lakh). Using **NumPy only** (not scikit-learn), create `mse`, `rmse` and `r2`, following the formulas in Step 4. The check compares your numbers with scikit-learn's.

### Practice
**Fit a three-feature model.** The starter makes 200 flats of another city with `make_flats3` and lists the three `features`. Do the following:

1. Split `df[features]` and `df["price_lakh"]` into `X_train, X_test, y_train, y_test` with `test_size=0.25` and `random_state=0`.
2. Fit a `LinearRegression` called `model` on the training part.
3. `coefs`: the three fitted coefficients (an array, in the order of `features`).
4. `test_r2`: the R-squared of the model on the **test** part.

Use the fitted model; do not type the numbers. Then look at your `coefs` and say in one sentence what the `metro_km` one means (compare with Step 3).

### Challenge
**Does the whole table beat one feature?** A **made-up** crop-yield table has 442 plots with ten features (standardised, so each has an average of about 0 and a spread of about 1; the names say what each feature stands for, not its unit). Only some of the ten really affect the yield; the rest are noise. The starter makes the table as `crops`. Using `test_size=0.2` and `random_state=42` for **one** split of the table:

- fit a model that uses only `rainfall_mm`, and a model that uses all ten features
- `r2_rain` and `r2_all`: the **test** R-squared of each model
- `better`: the text `"rainfall"` or `"all"`, whichever model has the higher test R-squared (decide from your two numbers, not by guessing)

Both models must be fitted on the same training plots and scored on the same test plots. Think first: what could go wrong if you scored the all-features model on its training plots?

## Common mistakes

### Reading a coefficient as the total effect
**What happens:** "each extra kilometre from the metro costs 3 lakh, full stop". **Why:** a coefficient is the change in the prediction when that one feature rises by one unit while the others are held fixed. In real life, distance may go with age, size and neighbourhood. **Fix:** say "holding area and bedrooms fixed" every time.

### Comparing coefficient sizes across different units
**What happens:** bedrooms has the bigger coefficient, so it seems to matter most. **Why:** the units differ (lakh per square foot versus lakh per bedroom). **Fix:** compare changes of a typical size, as in Step 8, or standardise the features (M03-L04).

### Believing R-squared must be between 0 and 1
**What happens:** a negative R2 on test data looks like a bug. **Why:** R2 compares the model with always guessing the average; a worse model goes below 0 (Step 6). **Fix:** read below 0 as "worse than the lazy model".

### Judging a model by its training R-squared
**What happens:** adding more columns always makes the training R2 look better (Step 7). **Why:** the model gets more freedom to fit noise. **Fix:** compare models on the same test split.

### Treating MSE as being in the target's units
**What happens:** "MSE is 43, so we miss by 43 lakh". **Why:** MSE is in squared units. **Fix:** take the square root (RMSE) before describing a typical miss.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A model predicts flat price in lakh rupees. Its metro_km coefficient is -3. What does that mean?

- **A.** Each extra kilometre from the metro lowers the predicted price by about 3 lakh, for flats with the same area and bedrooms
- **B.** Every flat is 3 lakh cheaper than the average flat
- **C.** Each extra kilometre lowers the predicted price by 3 per cent
- **D.** Metro distance explains 3 per cent of the price

<details><summary>Show answer</summary>

**Answer:** A. Each extra kilometre from the metro lowers the predicted price by about 3 lakh, for flats with the same area and bedrooms

A coefficient is the change in the prediction when that feature rises by one unit and the other features stay fixed. Its unit is lakh per kilometre, so -3 means 3 lakh less for each extra kilometre. It is not a percentage and it does not compare a flat with the average flat.

</details>

**Question 2.** What does this code print?

```python
from sklearn.metrics import mean_squared_error
print(mean_squared_error([2, 4], [3, 4]))
```

<details><summary>Show answer</summary>

**Answer:** `0.5`

The misses are 2 - 3 = -1 and 4 - 4 = 0. Squared they are 1 and 0, and the average of 1 and 0 is 0.5.

</details>

**Question 3.** Flat prices are in lakh rupees. In which units are the MSE and the RMSE?

- **A.** MSE in lakh, RMSE in lakh
- **B.** MSE in lakh squared, RMSE in lakh
- **C.** MSE in lakh, RMSE in lakh squared
- **D.** Both are plain numbers without units

<details><summary>Show answer</summary>

**Answer:** B. MSE in lakh squared, RMSE in lakh

Squaring the misses squares the unit, so MSE is in lakh squared. Taking the square root puts RMSE back into lakh, which is why RMSE is easier to read as a typical miss.

</details>

**Question 4.** True or false: on test data, R-squared can be negative.

<details><summary>Show answer</summary>

**Answer:** True

R-squared compares your model with the lazy model that always predicts the average. If your model misses by more than the lazy one on the test data, R-squared drops below 0. (Without a test set a fitted line cannot be worse than the average on its own training data, which is why many people believe R-squared is always between 0 and 1.)

</details>

**Question 5.** You add twenty columns of random numbers to the features. The training R-squared goes up. Which number shows that the new columns are useless?

- **A.** The training R-squared of the bigger model
- **B.** The test R-squared, which does not improve
- **C.** The number of columns
- **D.** The size of the largest coefficient

<details><summary>Show answer</summary>

**Answer:** B. The test R-squared, which does not improve

Adding features never lowers the training R-squared, even useless ones, so the training score cannot tell you. The test R-squared uses flats the model could not memorise, so useless features do not help there (and often hurt).

</details>

## Go deeper
- [scikit-learn User Guide 1.1: Linear Models](https://scikit-learn.org/stable/modules/linear_model.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. The section on ordinary least squares covers the model of this lesson. The rest of the page covers other linear models (ridge, lasso and more) and uses matrix notation, so skim it for now.
- [scikit-learn User Guide 3.4: Metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. A reference for all the scoring functions, including the regression ones (`mean_squared_error`, `r2_score`) used here. It is long and written for people who already know the ideas, so look up only the regression metrics for now; the classification metrics come in M04-L07.
