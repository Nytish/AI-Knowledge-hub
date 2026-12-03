---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M05-L06"
title: "PCA"
module: "M05"
objectives:
  - "You will be able to explain principal components as new axes along the directions of greatest spread and read explained_variance_ratio_ for a fitted PCA."
  - "You will be able to apply StandardScaler and PCA to a dataset and choose the number of components that keeps a target share (for example 90%) of the variance."
  - "You will be able to project data to two components for a plot, reconstruct it with inverse_transform, and explain what information is lost and why scaling changes the result."
duration_minutes: 75
difficulty: "intermediate"
prerequisites: ["M00-L03", "M03-L04"]
outcomes: ["OUT-M05-06"]
context_example: {"region": "global", "description": "Handwritten digits: 64 pixel values per image compressed to a few numbers and plotted in 2-D (bundled digits data)."}
resources: ["RES-SKLEARN-DECOMPOSITION", "RES-SKLEARN-EX-PCA-IRIS"]
notebook: "notebook.ipynb"
gpu: "none"
license_content: "CC-BY-SA-4.0"
license_code: "MIT"
---


# PCA

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m05-advanced-ml-unsupervised/m05-l06-pca/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M00-L03 and M03-L04.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn the ideas by reading this page. No account and no installation are needed. Every code example shows the output it really produced when the lesson was written. The self-check quiz is near the end of this page and also at the end of [the notebook](notebook.ipynb).
2. **In-browser runner.** The in-browser Python runner is available for lessons that use only standard Python. This lesson needs libraries (scikit-learn and others), so the runner is not available here: use option 3 to run the code.
3. **Run the notebook (Google Colab or local Jupyter).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer. This is the only way to run this lesson's code and exercises. Colab already has the libraries used here. On your own computer you need Python 3.10 or newer with the packages named at the top of the notebook.

Reading works on a phone. Running and typing the exercises is easier on a laptop or desktop computer.

### How a notebook works
A notebook is a page made of *cells*. A *code cell* contains Python. Click inside it and press *Shift + Enter* (or the Run button) to run it; the result appears directly below. Run the cells in order from top to bottom, because later cells use names created by earlier ones. If things get confusing, restart and run everything again from the top (in Colab: Runtime, then Restart and run all).

## Learning goals
By the end of this lesson:
1. You will be able to explain principal components as new axes along the directions of greatest spread and read explained_variance_ratio_ for a fitted PCA.
2. You will be able to apply StandardScaler and PCA to a dataset and choose the number of components that keeps a target share (for example 90%) of the variance.
3. You will be able to project data to two components for a plot, reconstruct it with inverse_transform, and explain what information is lost and why scaling changes the result.

## Why it matters
A handwritten digit in scikit-learn's bundled digits data is a tiny 8 x 8 picture: 64 numbers. You cannot plot 64 dimensions, and many of the 64 numbers move together (neighbouring pixels are similar). **Principal component analysis (PCA)** finds a few new numbers that summarise most of the variation, so you can plot the data in 2-D, store it more compactly, or feed fewer columns to a model.

The same idea summarises many soil and weather measurements per district into two "overall conditions" scores for a map, or wine chemistry into a couple of numbers. PCA is **unsupervised**: it never looks at labels, only at how the data spread.

## Intuition first
Imagine a cloud of points shaped like a long, thin rugby ball tilted on the page. To describe a point you could give its horizontal and vertical position, but a much better pair of axes exists: one running along the long direction of the ball and one across it. Along the long axis the points are spread out a lot; across it, very little. If you keep only the long-axis coordinate you lose little information.

That is PCA:

1. The **first principal component** is the direction in which the data are spread out the most (the largest **variance**, a measure of spread).
2. The **second principal component** is the direction of greatest remaining spread that is at right angles (perpendicular) to the first. And so on: with p columns you get p components, each perpendicular to all the earlier ones.
3. Each component comes with its **explained variance ratio**: the share of the total spread that lies along it. The shares add up to 1 (100%). Components are sorted from biggest share to smallest.
4. You keep the first few components and drop the rest. Dropping them loses some information; the explained variance ratio tells you how much you keep.

![A tilted oval cloud of dots. A long arrow along the long axis is labelled component 1. A shorter arrow at right angles is labelled component 2.](pca.svg)

**Text description of the diagram.** A tilted, elongated cloud of dots rises from lower left to upper right. A long arrow through its centre along the long direction is labelled "component 1: most spread". A shorter arrow through the centre, at right angles to it, is labelled "component 2: what is left". Projecting each dot onto component 1 alone gives one number per dot that keeps most of the information.

Each component is a **weighted mix of all the original columns**, not a selection of some of them. And because PCA looks only at spread, **scaling matters**: a column measured in large numbers has a large spread, so it would dominate the first component. Standardise the columns first unless they already share one natural scale (like the pixels of an image).

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. Every output is what the code really printed (library versions can change the last digits, and a component's sign can flip between versions: an axis pointing the opposite way carries the same information).

### Step 1 -- PCA on a stretched cloud of points
200 synthetic points whose two coordinates move in opposite directions (when `u` is high, `v` tends to be low). PCA finds the axes along which the cloud is spread out most. Each axis is described by a direction vector of length 1 (a unit vector), and the axes are perpendicular to each other.

```python
rng = np.random.default_rng(5)
u = rng.standard_normal(200)
v = -0.6 * u + 0.4 * rng.standard_normal(200)
cloud = np.column_stack([u, v])

pca_cloud = PCA(n_components=2).fit(cloud)
print("share of the variance on each new axis:", pca_cloud.explained_variance_ratio_.round(3))
print("axis 1 direction:", pca_cloud.components_[0].round(3))
print("axis 2 direction:", pca_cloud.components_[1].round(3))
print("dot product of the two axes:", round(float(pca_cloud.components_[0] @ pca_cloud.components_[1]), 6))
```

```text
share of the variance on each new axis: [0.922 0.078]
axis 1 direction: [ 0.836 -0.548]
axis 2 direction: [0.548 0.836]
dot product of the two axes: 0.0
```


Almost all of the spread lies on axis 1. The two axes are perpendicular (dot product 0), as promised.

### Step 2 -- scale, fit, and read the variance shares
Iris has four measurements per flower. We standardise them (each column mean 0, spread 1) and fit PCA with all four components. PCA centres the data itself, but it does **not** rescale it: that is our job.

```python
iris = load_iris()
Z_iris = StandardScaler().fit_transform(iris.data)
pca_iris = PCA().fit(Z_iris)
ratios = pca_iris.explained_variance_ratio_
print("variance share per component:", ratios.round(3))
print("cumulative share            :", np.cumsum(ratios).round(3))
```

```text
variance share per component: [0.73  0.229 0.037 0.005]
cumulative share            : [0.73  0.958 0.995 1.   ]
```


To keep at least 95% of the variance, count how many components it takes for the cumulative share to reach 0.95. A loop that stops at the first count that reaches the target does it.

```python
cumulative = np.cumsum(ratios)
for n_keep in range(1, len(cumulative) + 1):              # try 1, 2, 3, ... components
    if cumulative[n_keep - 1] >= 0.95:                    # position 0 of cumulative is ONE component
        break
print("components needed for 95% of the variance:", n_keep)
```

```text
components needed for 95% of the variance: 2
```


The first two components of the four iris measurements already hold more than 95% of the variance (0.958), so a 2-D plot of iris loses little.

```python
print(pd.DataFrame(pca_iris.components_[:2], columns=iris.feature_names, index=["component 1", "component 2"]).round(2).to_string())
```

```text
             sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
component 1               0.52             -0.27               0.58              0.56
component 2               0.38              0.92               0.02              0.07
```


Both rows use all four columns with non-zero weights: components are mixes, not a subset of columns. Component 1 gives large weights of the same sign to sepal length, petal length and petal width, so it roughly behaves like an "overall flower size" score.

### Step 3 -- why scaling changes the answer
Suppose petal length had been recorded in units 100 times smaller than the others, so its numbers are 100 times bigger. We simulate that by multiplying the column by 100.

```python
iris_mixed = iris.data.copy()
iris_mixed[:, 2] = iris_mixed[:, 2] * 100
print("first component's share, unscaled mixed units:", round(PCA().fit(iris_mixed).explained_variance_ratio_[0], 4))
print("first component's share, standardised        :", round(ratios[0], 4))
```

```text
first component's share, unscaled mixed units: 1.0
first component's share, standardised        : 0.7296
```


With one column made 100 times larger, the first component is almost entirely that one column. PCA has not discovered anything; it has just noticed which numbers are big. Standardising first removes that effect.

### Step 4 -- from 64 numbers to 2, and back
Each handwritten digit in scikit-learn's bundled digits data is an 8 x 8 picture: 64 pixel values. We project all 1,797 images onto the first two components.

```python
digits = load_digits()
X_dig = digits.data
pca2 = PCA(n_components=2).fit(X_dig)
coords = pca2.transform(X_dig)
print("shape before:", X_dig.shape, "| after:", coords.shape)
print("variance share of the two components:", pca2.explained_variance_ratio_.round(3),
      "| together:", round(float(pca2.explained_variance_ratio_.sum()), 3))
```

```text
shape before: (1797, 64) | after: (1797, 2)
variance share of the two components: [0.149 0.136] | together: 0.285
```


```python
print("components  mean squared error per pixel")
for k in (2, 10, 40):
    p = PCA(n_components=k).fit(X_dig)
    restored = p.inverse_transform(p.transform(X_dig))
    print(f"{k:>10}  {((X_dig - restored) ** 2).mean():10.3f}")
```

```text
components  mean squared error per pixel
         2      13.421
        10       4.914
        40       0.221
```


More components give a better reconstruction: the error falls fast at first and then slowly. The two components together keep only about 29% of the variance, so a 2-D picture of the digits leaves out most of the information: **most of the variance lies in components that the 2-D plot does not show**.

If you run the plotting cell in the notebook you see the 2-D scatter with each digit drawn as its own character, and one digit rebuilt from 2, 10 and 40 components: it becomes easier to recognise as the number of components grows.

### Step 5 -- PCA inside a pipeline
If PCA is a preprocessing step before a classifier, fit it inside the cross-validated pipeline so each fold learns its axes from its own fitting rows (the leakage rule again).

```python
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
pipe = make_pipeline(StandardScaler(), PCA(n_components=2), LogisticRegression())
acc = cross_val_score(pipe, iris.data, iris.target, cv=cv)
print(f"iris, two components, logistic regression: accuracy {acc.mean():.3f} +/- {acc.std():.3f}")
```

```text
iris, two components, logistic regression: accuracy 0.920 +/- 0.027
```


## Exercises
Do these in the notebook (Google Colab or local Jupyter). This lesson needs libraries (scikit-learn and others), so the in-browser Python runner is not available: use option 3. Each exercise has a **starter cell** with `...` where your answer goes, and a **check cell** right below it. Replace every `...`, run the starter cell with *Shift + Enter*, then run the check cell.

If your answer is not right yet, the check cell stops with a message such as `AssertionError: Not yet. Hint: ...`. That is normal: read the hint (the last line), change your answer, run both cells again. If you see `NameError`, a name has not been created: run the cells above it, and make sure your cell assigns the variable (for example `mean_score = ...`) instead of only printing it. When the answer is right the check prints `Correct!`.

### Warm-up
**Fit PCA on a stretched cloud.** The 200 synthetic points in `stretched` (two correlated columns) are given. Fit `PCA(n_components=2)` on them and store it in `pca_w`. Store the explained variance ratios in `ratios_w` and the length (norm) of the first component's direction vector, `pca_w.components_[0]`, in `len_first`. The check tests that the ratios add up to 1, that the first component holds more than 90% of the variance, and that the direction has length 1.

### Practice
**How many components keep 90% of the digits' variance?** Use the digits images `X_dig` (from the worked example; 1,797 images of 64 pixel values). All pixels share one scale, so do **not** standardise them. Fit `PCA()` with all components (store it in `pca_all`), compute the cumulative explained variance in `cum_var`, and store in `n_90` the **smallest number of components** whose cumulative share is at least 0.90.

### Challenge
**Wine: scaling, reconstruction and information lost.** The 178 wines in scikit-learn's bundled wine data have 13 chemical measurements on very different scales (`wine_X`). Compute:

- `first_unscaled`: the first explained variance ratio of `PCA().fit(wine_X)`;
- `first_scaled`: the first explained variance ratio after `StandardScaler().fit_transform(wine_X)` (store the scaled table in `wine_Z`);
- `recon_mse`: the mean squared reconstruction error of the **scaled** table with 2 components (`PCA(2)`, then `transform`, then `inverse_transform`, then the mean of the squared differences);
- `kept_by_two`: the share of the scaled table's total variance kept by 2 components;
- `recon_vs_kept`: `True` or `False`: is `recon_mse` equal to `1 - kept_by_two`? Check it with `np.isclose`, then ask yourself why (hint: after standardising, every column has variance 1).

Then notice two things: how much the unscaled first component hogs, and how much of the variance two components miss.


## Common mistakes

### Thinking PCA selects some of the original columns
**What happens:** you say "PCA kept sepal length and petal width". **Why:** every component is a weighted mix of all the columns (Step 2). **Fix:** read the loadings in `components_` to see the mix, and remember that selecting columns is a different task.

### Skipping scaling
**What happens:** the first component simply follows the column with the biggest numbers (Step 3). **Why:** PCA maximises variance, and variance depends on the units. **Fix:** `StandardScaler` first, unless all columns share one natural scale.

### Believing PCA uses the labels or finds the best directions for classification
**What happens:** you expect the classes to be neatly separated on the first components. **Why:** PCA is unsupervised: it follows the spread of the data, not the classes. The direction of greatest spread need not be the direction that separates the classes. **Fix:** treat PCA as a summary of the data; check class separation separately.

### Treating a 2-D PCA plot as the whole story
**What happens:** you see overlapping classes and conclude that they cannot be separated. **Why:** the first two components may hold only a small part of the variance (under a third for the digits in Step 4). **Fix:** always report the explained variance ratio next to the plot.

### Fitting PCA on all data before the train/test split
**What happens:** a test score is slightly too good. **Why:** the axes were computed using the test rows (leakage). **Fix:** put PCA in a `Pipeline` (Step 5) so it is fitted on training rows only.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of [the notebook](notebook.ipynb).

**Question 1.** What is the first principal component?

- **A.** The original column with the largest values
- **B.** The direction in which the data are spread out the most
- **C.** The direction that best separates the class labels
- **D.** The row with the highest variance

<details><summary>Show answer</summary>

**Answer:** B. The direction in which the data are spread out the most

The first principal component is the direction of greatest variance (spread). PCA never uses class labels, and a component is a mix of all columns, not one original column.

</details>

**Question 2.** Four points lie almost on a straight line. What does this print?

```python
import numpy as np
from sklearn.decomposition import PCA
X = np.array([[1.0, 2.0], [2.0, 4.1], [3.0, 5.9], [4.0, 8.2]])
print(round(PCA().fit(X).explained_variance_ratio_.sum(), 6))
```

<details><summary>Show answer</summary>

**Answer:** `1.0`

With all components kept (here two), the explained variance ratios add up to 1.0: together the components describe all of the variance.

</details>

**Question 3.** The cumulative explained variance for components 1 to 4 is [0.40, 0.70, 0.85, 0.93]. How many components keep at least 90% of the variance?

- **A.** 2
- **B.** 3
- **C.** 4
- **D.** 1

<details><summary>Show answer</summary>

**Answer:** C. 4

Count how many components it takes for the cumulative share to reach 0.90. Three components give 0.85, which falls short; four give 0.93, which is enough.

</details>

**Question 4.** Why does unscaled wine data give one component that holds almost all of the variance?

- **A.** Wine is special
- **B.** One column is measured in much larger numbers, so it has by far the largest variance and dominates the direction of greatest spread
- **C.** PCA always puts most variance in the first component
- **D.** The data have no noise

<details><summary>Show answer</summary>

**Answer:** B. One column is measured in much larger numbers, so it has by far the largest variance and dominates the direction of greatest spread

PCA maximises variance, and variance depends on units. A column with large numbers has a large variance. After standardising, every column has variance 1 and the share spreads out.

</details>

**Question 5.** True or false: PCA uses the class labels to find its components.

<details><summary>Show answer</summary>

**Answer:** False

PCA is unsupervised: it follows only the spread of the data. Its directions need not separate the classes.

</details>

## Go deeper
- [scikit-learn User Guide 2.5: Decomposing signals in components (matrix factorization problems)](https://scikit-learn.org/stable/modules/decomposition.html) -- scikit-learn developers; free public documentation, BSD-3-Clause licensed code. The PCA section covers the options (choosing components by variance share, randomised solvers, incremental PCA) and the other decomposition methods.
- [scikit-learn example: Principal Component Analysis (PCA) on Iris Dataset](https://scikit-learn.org/stable/auto_examples/decomposition/plot_pca_iris.html) -- scikit-learn developers; free. A short worked example of projecting iris onto its principal components, with a 3-D picture of the data and the 2-D result.
- Data credit: the Optical Recognition of Handwritten Digits data (scikit-learn `load_digits`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).
- Data credit: the Iris data (scikit-learn `load_iris`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).
- Data credit: the Wine recognition data (scikit-learn `load_wine`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
