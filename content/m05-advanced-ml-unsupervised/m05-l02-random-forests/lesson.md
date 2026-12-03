---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M05-L02"
title: "Random forests"
module: "M05"
objectives:
  - "You will be able to explain how bagging (bootstrap samples) and random feature choice at each split make many different trees whose averaged vote has lower variance."
  - "You will be able to train a RandomForestClassifier and compare it with a single decision tree using the same stratified cross-validation splits."
  - "You will be able to compute permutation importance on held-out data and explain why impurity-based importance can mislead."
duration_minutes: 70
difficulty: "intermediate"
prerequisites: ["M05-L01", "M04-L05"]
outcomes: ["OUT-M05-02"]
context_example: {"region": "global", "description": "Classifying tumour measurements (bundled breast-cancer data) where one deep tree is unstable but a forest is reliable."}
resources: ["RES-SKLEARN-ENSEMBLE", "RES-SKLEARN-PERMUTATION-IMPORTANCE"]
notebook: "notebook.ipynb"
gpu: "none"
license_content: "CC-BY-SA-4.0"
license_code: "MIT"
---


# Random forests

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m05-advanced-ml-unsupervised/m05-l02-random-forests/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 70 minutes (less if you only read). Prerequisites: M05-L01 (bias, variance and cross-validation) and M04-L05 (decision trees).*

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
1. You will be able to explain how bagging (bootstrap samples) and random feature choice at each split make many different trees whose averaged vote has lower variance.
2. You will be able to train a RandomForestClassifier and compare it with a single decision tree using the same stratified cross-validation splits.
3. You will be able to compute permutation importance on held-out data and explain why impurity-based importance can mislead.

## Why it matters
A single decision tree that is allowed to grow deep can fit its training rows perfectly, and that is exactly its weakness: change a few training rows and you get a rather different tree (high variance, as in M05-L01). We will classify tumour samples from the breast-cancer dataset that ships with scikit-learn, where one deep tree is unstable but a forest of trees is steadier. *This is a teaching dataset used to learn a method. Nothing here is medical advice, and these models must never be used to diagnose anyone.*

Forests are one of the most widely used methods for table-shaped data because they work well with little tuning, need no feature scaling, and come with ways to ask which columns mattered.

## Intuition first
Ask 200 people to guess the number of sweets in a jar. Individual guesses are far off in both directions, but the average of all guesses is often surprisingly close, because the errors point in different directions and partly cancel. A **random forest** does the same with decision trees.

To make the trees' errors differ, a forest does two things:

1. **Bagging** (bootstrap aggregating). Every tree is trained on its own **bootstrap sample**: rows drawn at random *with replacement* from the training rows. A tree sees about two thirds of the distinct rows; the rest are its **out-of-bag** rows.
2. **Random feature choice at each split.** When a tree looks for the best question to ask at a node, it may only consider a random subset of the columns (for classification, scikit-learn's default is the square root of the number of columns). This stops every tree from asking the same strong question first.

Each tree is grown deep, so each one is individually overfit (low bias, high variance). The forest **averages** many such trees: for classification, a majority vote. Averaging many different noisy guesses reduces the variance while the bias stays low.

![Training rows at the top. Three arrows lead to three different bootstrap samples, each to its own tree, and the three trees feed one box labelled vote.](bagging.svg)

**Text description of the diagram.** At the top, a box labelled "training rows". Three arrows go down to three boxes, "bootstrap sample 1", "bootstrap sample 2" and "bootstrap sample 3". Each sample feeds its own tree (tree 1, tree 2, tree 3). The three trees' predictions go into one box at the bottom labelled "majority vote = forest prediction".

Two consequences you will see in the lesson: adding trees makes the average more stable but does not make the forest overfit more, and a forest is no longer as easy to read as one tree, so we need tools such as **permutation importance** to ask which columns matter.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. Every output is what the code really printed (library versions can change the last digits).

### Step 1 -- draw one bootstrap sample by hand
A **bootstrap sample** is made by drawing rows *with replacement*: pick a row at random, write it down, put it back, and repeat until you have as many rows as the original. Some rows appear twice or more, others not at all.

```python
rng = np.random.default_rng(3)
original = np.arange(10)                       # ten row numbers
sample = rng.integers(0, 10, size=10)          # ten draws with replacement
print("bootstrap sample:", sample.tolist())
print("rows drawn more than once:", sorted({int(i) for i in sample if (sample == i).sum() > 1}))
print("rows never drawn (left out):", sorted(set(original.tolist()) - set(sample.tolist())))
```

```text
bootstrap sample: [8, 0, 1, 2, 1, 8, 8, 5, 0, 0]
rows drawn more than once: [0, 1, 8]
rows never drawn (left out): [3, 4, 6, 7, 9]
```


With only ten draws, several rows typically appear more than once and some do not appear at all. Those left-out rows are the out-of-bag rows.

```python
big = np.random.default_rng(11).integers(0, 5000, size=5000)
print("fraction of distinct rows:", round(len(np.unique(big)) / 5000, 3))
```

```text
fraction of distinct rows: 0.631
```


### Step 2 -- a vote of three trees
Each row below is one tree's predicted class (0 or 1) for five patients. The forest predicts the class with most votes.

```python
tree_votes = np.array([[0, 1, 1, 0, 1],
                       [0, 1, 0, 0, 1],
                       [1, 1, 0, 0, 0]])
forest_vote = (tree_votes.sum(axis=0) >= 2).astype(int)
print("votes for class 1 per patient:", tree_votes.sum(axis=0).tolist())
print("forest prediction:", forest_vote.tolist())
```

```text
votes for class 1 per patient: [1, 3, 1, 0, 2]
forest prediction: [0, 1, 0, 0, 1]
```


Patient 1 (the second column; we count from 0) gets 3 votes of 3; patient 3 gets none. The forest simply counts.

### Step 3 -- one tree against a forest, on six different splits
The bundled breast-cancer data have 569 tumour samples, 30 measurements each, labelled benign or malignant. (This is a teaching dataset only; nothing here is medical advice.) For each of six random train/test splits we fit one deep tree and one forest of 100 trees and record the test accuracy.

```python
X, y = load_breast_cancer(return_X_y=True)
print("rows, features:", X.shape, "| class counts:", np.bincount(y).tolist())

tree_acc, forest_acc = [], []
for seed in range(6):
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.25, random_state=seed, stratify=y)
    tree_acc.append(DecisionTreeClassifier(random_state=0).fit(Xa, ya).score(Xb, yb))
    forest_acc.append(RandomForestClassifier(n_estimators=100, random_state=0).fit(Xa, ya).score(Xb, yb))
print("single tree:", np.round(tree_acc, 3))
print("forest     :", np.round(forest_acc, 3))
print(f"mean accuracy: tree {np.mean(tree_acc):.3f}, forest {np.mean(forest_acc):.3f}")
```

```text
rows, features: (569, 30) | class counts: [212, 357]
single tree: [0.902 0.937 0.916 0.951 0.951 0.93 ]
forest     : [0.944 0.944 0.965 0.965 0.972 0.972]
mean accuracy: tree 0.931, forest 0.960
```


The forest is better on average than a single tree across the six splits, and its scores move less from split to split than the tree's do. Compare the two rows above to check.

### Step 4 -- do more trees overfit?
Same split, forests with 1 to 300 trees. `oob_score_` is the accuracy on each tree's *out-of-bag* rows (the rows its bootstrap sample left out), a free validation estimate; it needs at least a few dozen trees to be defined.

```python
Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.25, random_state=1, stratify=y)
print("trees  test accuracy  out-of-bag accuracy")
for n in (1, 5, 25, 100, 300):
    rf = RandomForestClassifier(n_estimators=n, oob_score=(n >= 25), random_state=0).fit(Xa, ya)
    oob = f"{rf.oob_score_:.3f}" if n >= 25 else "   -"
    print(f"{n:>5}  {rf.score(Xb, yb):13.3f}  {oob:>19}")
```

```text
trees  test accuracy  out-of-bag accuracy
    1          0.895                    -
    5          0.944                    -
   25          0.951                0.958
  100          0.944                0.967
  300          0.944                0.962
```


One tree is clearly weaker. After a few dozen trees the accuracy stops improving, and it does **not** get worse as trees are added: more trees cost time, not accuracy. (Small differences between the later rows are noise from the particular test split.)

### Step 5 -- impurity importance versus permutation importance
We take five wine measurements and add one column of pure random noise, then ask a forest which columns matter. `feature_importances_` (impurity importance) is computed from the training data while the trees are built. **Permutation importance** shuffles one column of *held-out* data and measures how much the score drops.

```python
wine = load_wine()
names = list(wine.feature_names[:5]) + ["random_noise"]
noise = np.random.default_rng(0).standard_normal(len(wine.target))
Xw = np.column_stack([wine.data[:, :5], noise])
Xa, Xb, ya, yb = train_test_split(Xw, wine.target, test_size=0.3, random_state=0, stratify=wine.target)
rf = RandomForestClassifier(n_estimators=100, random_state=0).fit(Xa, ya)
perm = permutation_importance(rf, Xb, yb, n_repeats=10, random_state=0)
print(f"held-out accuracy: {rf.score(Xb, yb):.3f}")
print(f"{'feature':<22}{'impurity':>9}{'permutation':>13}")
for i, name in enumerate(names):
    print(f"{name:<22}{rf.feature_importances_[i]:9.3f}{perm.importances_mean[i]:13.3f}")
```

```text
held-out accuracy: 0.870
feature                impurity  permutation
alcohol                   0.297        0.270
malic_acid                0.210        0.087
ash                       0.099        0.004
alcalinity_of_ash         0.152        0.100
magnesium                 0.161        0.019
random_noise              0.081       -0.006
```


Read the two columns. The impurity importances are shares that add up to 1, so the useless `random_noise` column still gets a non-zero share: impurity importance is computed from the training rows, where a column of random numbers can look useful for a split simply by chance. Permutation importance is measured on held-out rows, where chance patterns do not help, so the noise column is close to zero (it can even be slightly negative, which just means "no effect"). For this reason prefer permutation importance on held-out data when you want to know what the model really uses. Neither method tells you a column *causes* anything, and when two columns carry the same information they can share or hide each other's importance.

## Exercises
Do these in the notebook (Google Colab or local Jupyter). This lesson needs libraries (scikit-learn and others), so the in-browser Python runner is not available: use option 3. Each exercise has a **starter cell** with `...` where your answer goes, and a **check cell** right below it. Replace every `...`, run the starter cell with *Shift + Enter*, then run the check cell.

If your answer is not right yet, the check cell stops with a message such as `AssertionError: Not yet. Hint: ...`. That is normal: read the hint (the last line), change your answer, run both cells again. If you see `NameError`, a name has not been created: run the cells above it, and make sure your cell assigns the variable (for example `mean_score = ...`) instead of only printing it. When the answer is right the check prints `Correct!`.

### Warm-up
**One bootstrap sample.** Draw one bootstrap sample of 1000 row numbers from a table of 1000 rows: use the generator `rng_b` and `integers(0, 1000, 1000)` (draws *with replacement*). Store in `frac_unique` the fraction of the 1000 positions that are **distinct** row numbers in your sample (use `np.unique`). The result should be close to 0.632.

### Practice
**Tree against forest with the same folds.** On the whole breast-cancer table (`X_bc`, `y_bc`; a teaching dataset, not medical advice), compare one `DecisionTreeClassifier(random_state=0)` with a `RandomForestClassifier(n_estimators=200, random_state=0)` using the **same** stratified 5-fold splits (`skf`, already built, shuffled with `random_state=0`). Store the mean cross-validated accuracy of each in `tree_cv` and `forest_cv`.

### Challenge
**Which crop columns matter? Permutation importance on held-out plots.** A synthetic table of 500 plots has the columns `rainfall_mm`, `fertiliser_kg`, `temp_c` and `noise` (a random column that has no effect on yield by construction). The cell builds it and splits it into `Xc_train` / `Xc_test`.

1. Fit `RandomForestRegressor(n_estimators=200, random_state=0)` on the **training** plots.
2. Compute `permutation_importance` on the **test** plots with `n_repeats=10` and `random_state=0`. Store the mean importances (`.importances_mean`) in `perm_mean`.
3. Store the column names ranked from most to least important in `ranking` (a list of four names).
4. Store in `impurity_noise` the impurity importance (`feature_importances_`) of the `noise` column, and in `perm_noise` its permutation importance.

Why do it on the test plots? Think about the answer before you open the quiz at the end.


## Common mistakes

### Thinking more trees cause overfitting
**What happens:** you keep `n_estimators` small "to avoid overfitting". **Why:** every tree is trained independently; adding trees averages more votes and stabilises the result (Step 4). **Fix:** use enough trees for the score to settle (often 100 to a few hundred) and tune depth or leaf size if you need to control overfitting.

### Believing each tree sees all rows and all columns
**What happens:** you expect a forest to equal many copies of the same tree. **Why:** each tree gets its own bootstrap sample and each split considers only a random subset of the columns. **Fix:** remember the two sources of randomness; they are the whole point.

### Reading `feature_importances_` as the truth
**What happens:** a pure-noise column gets a non-zero share (Step 5). **Why:** impurity importance is computed on the training rows and favours columns that offer many ways to split. **Fix:** compute permutation importance on held-out data and compare the two.

### Scaling the features for a forest
**What happens:** you add a `StandardScaler` out of habit. **Why:** a tree split asks "is this value above a threshold?", and rescaling a column changes only the threshold, not which rows fall on each side. **Fix:** skip scaling for tree-based models (it does no harm, it is just unnecessary).

### Treating a forest as interpretable as one tree
**What happens:** you try to read "the" rules of the model. **Why:** a forest is hundreds of different trees voting. **Fix:** use importance measures to see what matters, and remember they describe the model, not the world.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of [the notebook](notebook.ipynb).

**Question 1.** Which two things make the trees in a random forest different from each other? (choose two)

- **A.** Each tree is trained on its own bootstrap sample of the rows
- **B.** At each split a tree may only consider a random subset of the columns
- **C.** Each tree uses a different learning rate
- **D.** Each tree is trained on different class labels

<details><summary>Show answer</summary>

**Answer:** A. Each tree is trained on its own bootstrap sample of the rows and B. At each split a tree may only consider a random subset of the columns

Bagging (bootstrap rows) and random column choice at each split are the two sources of randomness. Random forests have no learning rate (that belongs to boosting), and all trees learn the same labels.

</details>

**Question 2.** Roughly what fraction of the distinct training rows does one bootstrap sample contain?

- **A.** About 37%
- **B.** About 63%
- **C.** 100%
- **D.** About 90%

<details><summary>Show answer</summary>

**Answer:** B. About 63%

Drawing n rows with replacement from n rows leaves out about 37% of them, so a sample holds about 63% of the distinct rows (the 5000-draw experiment in Step 1 gave 0.631).

</details>

**Question 3.** Three trees give these predictions for four rows (one row per tree). What does the majority vote print?

```python
import numpy as np
votes = np.array([[1, 0, 1, 1], [0, 0, 1, 1], [1, 0, 0, 1]])
print((votes.sum(axis=0) >= 2).astype(int).tolist())
```

<details><summary>Show answer</summary>

**Answer:** `[1, 0, 1, 1]`

The column sums are 2, 0, 2 and 3. A row is predicted as class 1 when at least two of the three trees say 1, giving [1, 0, 1, 1].

</details>

**Question 4.** True or false: raising n_estimators from 100 to 500 is a main cause of overfitting in a random forest.

<details><summary>Show answer</summary>

**Answer:** False

More trees average more votes, which stabilises the forest. Accuracy usually levels off rather than getting worse; the extra trees cost only time and memory. Overfitting in a forest is controlled by things like tree depth and leaf size.

</details>

**Question 5.** A random ID column gets impurity importance 0.02 but permutation importance (on test data) of 0.00. Which should you trust, and why?

- **A.** The impurity value: it uses more rows
- **B.** The permutation value: it measures the drop in score on held-out rows, where a random column cannot help
- **C.** Neither: importances are always random
- **D.** Both are equally reliable

<details><summary>Show answer</summary>

**Answer:** B. The permutation value: it measures the drop in score on held-out rows, where a random column cannot help

Impurity importance is computed from the training rows, where a random column can look useful by chance. Permutation importance on held-out data asks whether shuffling the column hurts predictions on unseen rows; for a random ID it does not.

</details>

## Go deeper
- [scikit-learn User Guide 1.11: Ensembles: Gradient boosting, random forests, bagging, voting, stacking](https://scikit-learn.org/stable/modules/ensemble.html) -- scikit-learn developers; free public documentation, BSD-3-Clause licensed code. The random-forest section explains the parameters (`max_features`, `max_depth`, out-of-bag estimates); the same page covers boosting, which is the next lesson.
- [scikit-learn User Guide 5.2: Permutation feature importance](https://scikit-learn.org/stable/modules/permutation_importance.html) -- scikit-learn developers; free. Explains the method used in Step 5, why it should be computed on held-out data, and how correlated features can mislead it.
- Data credit: the Breast Cancer Wisconsin (Diagnostic) data (scikit-learn `load_breast_cancer`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).
- Data credit: the Wine recognition data (scikit-learn `load_wine`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
