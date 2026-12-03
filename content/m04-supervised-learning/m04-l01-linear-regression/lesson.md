---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M04-L01"
title: "Linear regression"
module: "M04"
objectives:
  - "You will be able to explain a fitted line as a model and state what its slope and intercept mean in the units of the problem."
  - "You will be able to fit a one-feature LinearRegression model with scikit-learn on a training split and read coef_ and intercept_."
  - "You will be able to make predictions, compute residuals on test data and say why predicting far outside the training range is risky."
duration_minutes: 60
difficulty: beginner
prerequisites: ["M03-L06", "M00-L02"]
outcomes: ["OUT-M04-01"]
context_example: {region: india, description: "Flat prices in a growing city: price in lakh rupees against carpet area in square feet, for synthetic flats."}
resources: ["RES-SKLEARN-LINEAR-MODELS", "RES-SKLEARN-EX-OLS-RIDGE"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Linear regression

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m04-supervised-learning/m04-l01-linear-regression/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 60 minutes (less if you only read). Prerequisites: M03-L06 (pipelines and the fit/predict pattern) and M00-L02 (the equation of a line). Recommended first: M03-L05 (train/test splits).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python. This lesson needs libraries (NumPy, matplotlib and scikit-learn), so the runner is **not available** here: use option 3.
3. **Run the full notebook (needed to do the exercises).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python with NumPy, matplotlib and scikit-learn installed).

Reading works on a phone. Running and typing the exercises is easier on a laptop or desktop computer.

### How a notebook works
A notebook is a page made of *cells*. A *code cell* contains Python code. To run it, click inside it and press *Shift + Enter* (or the Run button next to it). The result appears in the *output area* directly below the cell. Run the cells in order, from top to bottom, because later cells use names created in earlier ones. If things get confusing, restart and run everything again from the top: in Colab use the *Runtime* menu; in Jupyter (free notebook software you install on your own computer) use the *Kernel* menu.

## Learning goals
By the end of this lesson:
1. You will be able to explain a fitted line as a model and state what its slope and intercept mean in the units of the problem.
2. You will be able to fit a one-feature LinearRegression model with scikit-learn on a training split and read coef_ and intercept_.
3. You will be able to make predictions, compute residuals on test data and say why predicting far outside the training range is risky.

## Why it matters
A friend asks what a 900 square foot flat should cost. You have seen many sales, and you do not remember each one, but you have a feeling: "about 5,000 rupees per square foot, on top of a base price". You just turned a pile of examples into a **rule** you can apply to a flat you have never seen. That is what a machine-learning *model* is. Predicting a *number* from other numbers, as here, is called **regression**, and it is the simplest kind of **supervised learning**: learning from examples where the right answer (the price) is known.

A straight line is the simplest such rule, and it is the building block of much that follows in this module: more features (M04-L02), a way to find the line by trial and improvement (M04-L03), and a version for yes/no answers (M04-L04). Prices in this lesson are in **lakh rupees** (1 lakh = 100,000 rupees); the same ideas work in any currency and unit.

## Intuition first
Picture a chart with area along the bottom and price up the side, one circle per flat. The circles rise to the right in a loose band. If you laid a ruler across the band, you could slide and tilt it until it looks "in the middle". Each circle then sits a little above or below the ruler. The vertical gap between a circle and the ruler is the **residual**: the real price minus the price the ruler predicts.

A good ruler position leaves small gaps overall; a bad one leaves large gaps. Linear regression is "find the best ruler position" done by arithmetic instead of by eye. The ruler's tilt is the **slope** (how much the price goes up for one extra square foot) and where it starts on the side axis is the **intercept**. No formula is needed yet: you meet the equation after you have seen it work.

![A scatter of flat prices rising with area, a straight line through the middle, one dashed vertical residual, and a hatched zone to the right where there is no data.](lines-and-residuals.svg)

**Text description of the diagram.** The horizontal axis is area in square feet and the vertical axis is price in lakh rupees. Sixteen round dots rise from lower left to upper right with some scatter. A solid straight line, labelled "the line = the model", runs through the middle of the dots. One dot has a dashed vertical segment down or up to the line, labelled "residual (actual - predicted)". To the right of the last dot the line continues into a hatched zone labelled "no data here: be careful", the area where predictions are guesses.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed. All data here is made up by code with a fixed seed, so you get exactly these numbers.

### Setup (first notebook cell)
The notebook's first cell loads the libraries and defines the helper that makes the made-up flats. Readers of this page need it to follow the steps below:

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

def make_flats(seed, n, base, per_sqft, noise, lo, hi):
    """Made-up flats: price (lakh rupees) = base + per_sqft * area + random noise."""
    rng = np.random.default_rng(seed)
    area = rng.uniform(lo, hi, n)
    price = base + per_sqft * area + rng.normal(0, noise, n)
    return area, price
```

### Step 1 -- make some flats
We do not have real sales records, so a small function makes believable ones. For each flat it picks an area between `lo` and `hi` square feet, then sets the price to a base price plus a price per square foot, plus some random noise (the many things that are not area: floor, view, builder). The same seed always gives the same flats. Here we make 120 flats for a made-up city. The exercises later use another city. A *lakh* is 100,000, so a price of 60 lakh rupees is 6,000,000 rupees.

```python
area, price = make_flats(seed=1, n=120, base=10, per_sqft=0.08, noise=10, lo=500, hi=1800)
print("first five flats (area in sq ft, price in lakh rupees):")
for a, p in zip(area[:5], price[:5]):
    print(f"{a:7.1f} {p:7.1f}")
```

```text
first five flats (area in sq ft, price in lakh rupees):
 1165.4   109.9
 1735.6   164.1
  687.4    49.7
 1733.2   124.0
  905.4    88.6
```

### Step 2 -- look before you fit
Always plot first. Each circle is one flat.

```python
plt.scatter(area, price, facecolors="none", edgecolors="black")
plt.xlabel("area (square feet)")
plt.ylabel("price (lakh rupees)")
plt.title("120 flats: bigger usually costs more")
plt.show()
```

The picture (drawn in the notebook) shows 120 open circles rising from the lower left to the upper right in a loose band: larger flats usually cost more, but flats of the same size do not all cost the same. A straight line could summarise that trend.

### Step 3 -- a rule of thumb is already a model
An agent might say: "20 lakh as a base, plus about 5,000 rupees (0.05 lakh) for every square foot." That is a rule of thumb, and it is a **model**: a rule that turns an input (area) into a prediction (price). The gap between the real price and the prediction is the **residual** (actual minus predicted). A positive residual means the flat sold for more than the rule says.

```python
rule_slope, rule_intercept = 0.05, 20
rule_pred = rule_slope * area + rule_intercept
gap = price - rule_pred
print("area   actual  predicted  residual")
for a, p, q, g in zip(area[:3], price[:3], rule_pred[:3], gap[:3]):
    print(f"{a:6.0f} {p:7.1f} {q:10.1f} {g:9.1f}")
```

```text
area   actual  predicted  residual
  1165   109.9       78.3      31.6
  1736   164.1      106.8      57.3
   687    49.7       54.4      -4.6
```

### Step 4 -- let scikit-learn find the best line
A *better* line has smaller gaps overall. To compare lines with one number, square each gap (so up and down misses both count and big misses count extra) and add them up. The **line of best fit** is the line with the smallest such sum. Finding it is called **ordinary least squares**, and `LinearRegression` does it for us. You met `fit` and `predict` in M03-L06, and the train/test split in M03-L05: we fit on the training part and judge on the test part. One detail: scikit-learn wants the inputs as a table with one row per flat and one column per feature, so a single list of areas becomes a table with one column using `reshape(-1, 1)`.

```python
X = area.reshape(-1, 1)
X_train, X_test, y_train, y_test = train_test_split(X, price, test_size=0.25, random_state=0)

model = LinearRegression()
model.fit(X_train, y_train)
fitted_slope = model.coef_[0]
fitted_intercept = model.intercept_
print(f"slope     = {fitted_slope:.4f} lakh rupees per sq ft")
print(f"intercept = {fitted_intercept:.2f} lakh rupees")
```

```text
slope     = 0.0830 lakh rupees per sq ft
intercept = 5.96 lakh rupees
```

The **slope** is the change in predicted price for one extra square foot. Here it is 0.0830 lakh, which is about 8,300 rupees per square foot, because 1 lakh is 100,000 rupees. It is *not* "8 per cent": the unit is lakh rupees per square foot. The **intercept** is the prediction when the area is 0. A flat of 0 square feet does not exist, so read the intercept as the line's starting height, a base price that helps the line fit, not as a real price.

In symbols, the model is: price = slope * area + intercept (in M00-L02 you wrote this as y = m*x + c; many books write b for the intercept, as we do from now on; x is the input, y the prediction, m the slope and b the intercept). Ordinary least squares picks the m and b with the smallest sum of squared residuals. We will see how a computer can search for them in M04-L03.

### Step 5 -- is the fitted line better than the rule of thumb?
Compare the two models on the test flats, which neither model has seen being fitted. `model.predict` gives the fitted line's predictions.

```python
def sum_squared_gaps(y_true, y_pred):
    return float(np.sum((y_true - y_pred) ** 2))

pred_test = model.predict(X_test)
rule_test = rule_slope * X_test[:, 0] + rule_intercept
print(f"rule of thumb: {sum_squared_gaps(y_test, rule_test):9.1f}")
print(f"fitted line:   {sum_squared_gaps(y_test, pred_test):9.1f}")
```

```text
rule of thumb:   15449.0
fitted line:      2614.8
```

### Step 6 -- residuals on the test flats
Residuals are computed on the test data: flats the line was not fitted to. This is the honest check, because the line has never seen them.

```python
residuals = y_test - pred_test
print("test flat   area  actual  predicted  residual")
for i in range(3):
    print(f"{i:9d} {X_test[i, 0]:6.0f} {y_test[i]:7.1f} {pred_test[i]:10.1f} {residuals[i]:9.1f}")
print(f"largest miss on the test flats: {np.max(np.abs(residuals)):.1f} lakh")
```

```text
test flat   area  actual  predicted  residual
        0    692    67.5       63.5       4.0
        1    841    71.7       75.8      -4.2
        2   1048    92.5       93.0      -0.5
largest miss on the test flats: 26.9 lakh
```

The line does not pass through every point: a model summarises a trend and leaves residuals. Some residuals are positive and some negative.

### Step 7 -- why far-away predictions are risky
The training flats range from about 500 to 1,800 square feet. The code returns a number for any area, but is it trustworthy?

```python
print(f"smallest and largest training area: {X_train.min():.0f} and {X_train.max():.0f} sq ft")
print(f"prediction for 1200 sq ft:   {model.predict([[1200]])[0]:7.1f} lakh")
print(f"prediction for 10000 sq ft:  {model.predict([[10000]])[0]:7.1f} lakh")
```

```text
smallest and largest training area: 509 and 1795 sq ft
prediction for 1200 sq ft:     105.6 lakh
prediction for 10000 sq ft:    836.5 lakh
```

**Question:** the model happily answers for 10,000 square feet. Is that answer trustworthy? Think first, then open the answer.

<details><summary>Show answer</summary>

No. The model has only seen flats of about 509 to 1795 square feet. Nothing in the data says that prices keep rising in a straight line for a flat several times bigger (a huge flat is a different kind of property, and price may rise faster or slower). Predicting outside the training range is called **extrapolation**. The code always returns a number, but the number is only a guess about a region the data never covered.

</details>

In the diagram above, the hatched zone is this danger zone: the line keeps going, but the data stops. One more caution: a steep fitted slope shows that, in this data, bigger flats go with higher prices (an association). It does not prove that adding area *causes* the price; for example, bigger flats may also be in nicer buildings.

## Exercises
Do these in the notebook (option 3 above): the exercises need the libraries, so they do not run in the in-browser runner. Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, or it stopped with an error before it finished. When your answer is right, the check prints `Correct!`.

### Warm-up
**Predict prices from a given line.** An agent uses this line: `slope = 0.06` (lakh rupees per square foot) and `intercept = 15` (lakh rupees). The starter has these and an array `areas` of three flats. Create:

- `pred`: a NumPy array with the predicted price of each flat (use `slope`, `intercept` and `areas`; do not type the prices yourself)
- `rupees_per_sqft`: what the slope means in **rupees** per extra square foot (a number; remember 1 lakh is 100,000 rupees)

### Practice
**Split and fit.** The starter makes 200 flats for a new city (`make_flats`, from the worked example) and puts the areas in a one-column table `X`. Do three things:

1. Split `X` and `price_lakh` with `train_test_split`, using `test_size=0.25` and `random_state=0`, into `X_train, X_test, y_train, y_test`.
2. Create a `LinearRegression` called `model` and fit it on the **training** part only.
3. Store the slope in `slope` and the intercept in `intercept` (plain numbers).

Use the fitted model to get the numbers; do not type them. The check compares your numbers with a reference fit on the same split.

### Challenge
**Find the worst miss.** This exercise uses the `model`, `X_test` and `y_test` from your Practice cell, so run Practice first (its check must print `Correct!`). Using the fitted `model` and the **test** flats, create:

- `residuals`: actual minus predicted price for each test flat (50 numbers)
- `worst_area`: the area (in square feet, one number) of the test flat the model misses by the most. A miss of -30 lakh is as bad as +30, so compare sizes, ignoring the sign.
- `pred_1000`: the model's predicted price for a 1,000 square foot flat

Think first: how will you turn the position of the biggest miss into an area? Use the variables; do not type the answers.

## Common mistakes

### Reading the slope without its units
**What happens:** you read a slope of 0.083 as "8 per cent" or as "0.083 rupees". **Why:** the slope has units: lakh rupees of price per square foot of area, so 0.083 lakh is about 8,300 rupees for each extra square foot. **Fix:** always say the slope as "change in the output unit per one unit of the input" and convert the lakh.

### Trusting a prediction far outside the data
**What happens:** the code gives a price for 10,000 square feet and it looks reasonable. **Why:** the line only describes the area range it was fitted on. Far outside that range the real relationship may bend. **Fix:** compare the input with the training range (as in Step 7) and treat anything outside it as a guess.

### Thinking the line passes through every point
**What happens:** you expect the predictions to equal the real prices and are surprised by residuals. **Why:** a model summarises a trend, and things the model does not know about (floor, view, builder) create scatter. **Fix:** expect residuals; judge the model by how small they are on test data.

### Reading association as cause
**What happens:** "the slope is steep, so adding area makes a flat cost more". **Why:** regression describes how the two columns move together in this data. Bigger flats may also be in better buildings, and the line cannot separate these. **Fix:** say "flats with more area tend to have higher prices in this data".

### Fitting and judging on the same flats
**What happens:** the fit looks great because you checked it on the flats it was fitted to. **Why:** a line is tuned to its training flats, so their residuals are optimistic. **Fix:** split first (M03-L05), fit on the training part, and compute residuals on the test part, as in Steps 4 to 6.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A model says the slope is 0.045 lakh rupees per square foot (1 lakh = 100,000 rupees). What does that mean?

- **A.** Each extra square foot adds about 45,000 rupees to the predicted price
- **B.** Each extra square foot adds about 4,500 rupees to the predicted price
- **C.** Each extra square foot adds 0.045 rupees to the predicted price
- **D.** The price rises by 4.5 per cent for each extra square foot

<details><summary>Show answer</summary>

**Answer:** B. Each extra square foot adds about 4,500 rupees to the predicted price

0.045 lakh is 0.045 x 100,000 = 4,500 rupees. The slope is measured in the units of the problem: lakh rupees of price per square foot of area. It is not a percentage, and it is not in plain rupees until you convert the lakh.

</details>

**Question 2.** In a fitted model for flat prices, what does the intercept tell you?

- **A.** The predicted price when the area is 0, which is the line's starting height and not a real flat
- **B.** The price of the cheapest flat in the data
- **C.** How much the price rises for each extra square foot
- **D.** The average size of the flats

<details><summary>Show answer</summary>

**Answer:** A. The predicted price when the area is 0, which is the line's starting height and not a real flat

The intercept is the prediction when the input is 0. No flat has an area of 0, so it is best read as the starting height of the line. The rise per square foot is the slope, and the cheapest flat is a data point, not a model parameter.

</details>

**Question 3.** After `model.fit(X_train, y_train)`, which attribute holds the slope of a one-feature LinearRegression?

- **A.** intercept_
- **B.** coef_
- **C.** score
- **D.** fit

<details><summary>Show answer</summary>

**Answer:** B. coef_

`coef_` holds one slope for each feature (an array, so `model.coef_[0]` for one feature). `intercept_` holds the intercept. `score` and `fit` are methods you call, not stored results.

</details>

**Question 4.** What does this code print? (A residual is actual minus predicted.)

```python
import numpy as np
y = np.array([50, 62])
y_pred = np.array([45, 66])
print(y - y_pred)
```

<details><summary>Show answer</summary>

**Answer:** `[ 5 -4]`

50 - 45 is 5 (the flat sold for more than predicted) and 62 - 66 is -4 (it sold for less). NumPy subtracts the two arrays entry by entry and prints the result with a space before the 5 so that the columns line up.

</details>

**Question 5.** True or false: if a line fits flats of 400 to 2,000 square feet very well, its prediction for a 10,000 square foot flat is just as reliable.

<details><summary>Show answer</summary>

**Answer:** False

The data says nothing about flats far outside the range it was fitted on, so the straight-line trend may not continue there. Predicting outside the training range (extrapolation) is a guess, even though the code returns a number.

</details>

## Go deeper
- [scikit-learn User Guide 1.1: Linear Models](https://scikit-learn.org/stable/modules/linear_model.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. Start with its first section on ordinary least squares, the method used here. The page then moves on to many other linear models (ridge, lasso and more) and uses matrix notation, so you can stop after the first section for now.
- [scikit-learn example: Ordinary Least Squares and Ridge Regression](https://scikit-learn.org/stable/auto_examples/linear_model/plot_ols_ridge.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. A short worked example that fits an ordinary least squares line and compares it with ridge regression, a variant that we do not cover in this lesson. Read it for the fit-and-plot rhythm; skip the ridge parts for now.
