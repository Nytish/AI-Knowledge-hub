---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M04-L05"
title: "Decision trees"
module: "M04"
objectives:
  - "You will be able to trace a prediction through a printed decision tree by following its if/else questions from the root to a leaf."
  - "You will be able to compute the Gini impurity of a node from class counts and explain how a tree chooses the split that lowers impurity most."
  - "You will be able to limit overfitting with max_depth or min_samples_leaf, choosing the setting on a validation split by comparing training and validation accuracy."
duration_minutes: 80
difficulty: intermediate
prerequisites: ["M04-L04"]
outcomes: ["OUT-M04-03"]
context_example: {region: india, description: "A loan officer's checklist turned into a tree: 'missed EMIs > 2? then income < 4 lakh?' on made-up loan-default data like that of M04-L04."}
resources: ["RES-SKLEARN-TREES", "RES-SKLEARN-EX-TREE-STRUCTURE"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Decision trees

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m04-supervised-learning/m04-l05-decision-trees/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read). Prerequisites: M04-L04 (logistic regression: classes, probabilities and thresholds). Recommended first: M03-L05 (train, validation and test splits).*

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
1. You will be able to trace a prediction through a printed decision tree by following its if/else questions from the root to a leaf.
2. You will be able to compute the Gini impurity of a node from class counts and explain how a tree chooses the split that lowers impurity most.
3. You will be able to limit overfitting with max_depth or min_samples_leaf, choosing the setting on a validation split by comparing training and validation accuracy.

## Why it matters
A lender's loan officer does not carry a formula in her head. She carries a **checklist**: "Has the applicant missed more than two instalments (EMIs, the fixed monthly payments of a loan)? If yes, refer to a senior officer. If not: is the income below 4 lakh rupees a year? If yes, ask for a guarantor. Otherwise approve." Every step is a yes/no question, and the answers lead you down a path to a decision.

That checklist is already a **decision tree**, one of the most used models in machine learning. A tree *learns* its own checklist from examples: which questions to ask, in which order, and where to cut each number. It is easy to read, it handles numbers of any size without rescaling, and it is the building block of random forests and boosted trees (M05-L02 and M05-L03), which win many real-world prediction tasks on tables.

A tree also teaches **overfitting** in its clearest form. Left alone, a tree keeps asking questions until it has memorised every training example, and then it does badly on new ones. In this lesson you learn to read a tree, to measure how "mixed" a group is, and to stop a tree growing too far using a validation split.

## Intuition first
Think of the game "20 questions". You ask a yes/no question, the answer narrows the possibilities, and you ask the next question. A **good question** splits the possibilities into groups that are each more alike than before ("is it an animal?"). A **bad question** leaves each group as mixed as it was ("does its name have more than 3 letters?").

A decision tree plays this game with the training data. The **root** is the first question. Each question is a **node** with two branches: *yes* goes left, *no* goes right (scikit-learn writes the test as "feature <= number": true goes left). A branch ends in a **leaf**, a group of borrowers where the tree stops asking. The leaf's **prediction** is the class most common among the training borrowers who landed there.

![A loan officer's checklist as a tree: "Missed more than 2 EMIs?" yes leads to "Refer to an officer"; no leads to "Income below 4 lakh?", whose yes leads to "Ask for a guarantor" and whose no leads to "Approve".](checklist-tree.svg)

**Text description of the diagram.** At the top is a square-cornered box with a thick border: "Missed more than 2 EMIs?". Its *yes* line goes down-left to a rounded grey box, "Refer to an officer". Its *no* line goes down-right to a second square-cornered box, "Income below 4 lakh?". That box has two lines: *yes* goes to a rounded grey box "Ask for a guarantor", and *no* goes to a rounded grey box "Approve". Square boxes are questions and rounded boxes are answers. The checklist is only an illustration; it is not fitted to data.

How does the tree decide which question is "good"? It needs a number for **how mixed a group is**. Count the borrowers in a group who repaid and who defaulted. If everyone in the group did the same thing, the group is **pure**: nothing is left to guess. If half repaid and half defaulted, the group is as mixed as it can be, and guessing is a coin toss. The **Gini impurity** is that number: 0 for a pure group, and for two classes up to 0.5 for a 50/50 group. The tree tries many possible questions and keeps the one after which the two new groups, weighted by their size, are **least mixed**. Then it repeats the game inside each new group.

## Worked example
We use a made-up lender's records: 500 borrowers with their annual income and loan size (both in lakh rupees; 1 lakh = 100,000 rupees), the number of EMIs they missed last year, and whether they defaulted (1) or repaid (0). The data is generated with a fixed seed, so you get exactly the numbers shown. The lender in this story has many risky loans, so far more than usual default; this makes the picture easier to see. Run each cell in the notebook, or read along here: the text under each block is what Python really printed. The exercises use other data (flowers and breast-cancer measurements), so nothing here gives away their answers.

### Setup (first notebook cell)
The notebook's first cell loads the libraries (the helper that makes the made-up borrowers is shown in Step 1):

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris, load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree

np.random.seed(0)
```

### Step 1 -- make the loan data
A small function makes the borrowers. A default is more likely with more missed EMIs, lower income and a bigger loan; chance still plays a part, as in real life.

```python
def make_loans(seed, n):
    """Made-up borrowers; the chance of default rises with missed EMIs and loan size, falls with income."""
    rng = np.random.default_rng(seed)
    income = rng.normal(6, 2, n).clip(1.5, 20).round(1)      # lakh rupees per year
    loan = rng.uniform(1, 15, n).round(1)                    # lakh rupees
    missed = np.minimum(rng.poisson(1.0, n), 6)              # EMIs missed last year
    z = -1.7 + 1.2 * missed - 0.55 * (income - 6) + 0.1 * (loan - 8)
    default = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    return pd.DataFrame({"income_lakh": income, "loan_lakh": loan,
                         "missed_emis": missed, "default": default})

loans = make_loans(0, 500)
print(loans.head())
print("share of borrowers who defaulted:", loans["default"].mean())
```

```text
   income_lakh  loan_lakh  missed_emis  default
0          6.3       12.7            1        0
1          5.7       10.1            0        0
2          7.3        4.5            1        0
3          6.2       14.1            0        1
4          4.9        7.2            3        1
share of borrowers who defaulted: 0.39
```

Each row is a borrower. The last column is the **label** we want to predict; the other three are the **features**.

### Step 2 -- split off a validation set
We hold back 30% of the borrowers as a **validation set**: borrowers the tree never sees while it learns, used to judge it and to choose its settings. (A separate test set, used once at the very end, comes in the challenge.) `stratify=y` keeps the default share the same in both parts.

```python
X = loans[["income_lakh", "loan_lakh", "missed_emis"]]
y = loans["default"]
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
print("train and validation sizes:", len(X_train), len(X_val))
print("repaid and defaulted in train:", np.bincount(y_train))
```

```text
train and validation sizes: 350 150
repaid and defaulted in train: [213 137]
```

The train part has 213 borrowers who repaid and 137 who defaulted.

### Step 3 -- fit a small tree and print it
`max_depth=2` allows at most two questions on any path. `export_text` prints the tree as indented if/else lines: every line starts with `|---`; a line with `<=` or `>` is a question, a line with `class:` is a leaf, and indentation shows how deep it is. `show_weights=True` adds, at each leaf, the **class counts** of the training borrowers who ended there, as `[repaid, defaulted]`.

```python
small_tree = DecisionTreeClassifier(max_depth=2, random_state=0)
small_tree.fit(X_train, y_train)
print(export_text(small_tree, feature_names=list(X.columns), show_weights=True))
print("training accuracy:", round(small_tree.score(X_train, y_train), 3))
print("validation accuracy:", round(small_tree.score(X_val, y_val), 3))
```

```text
|--- missed_emis <= 1.50
|   |--- income_lakh <= 5.25
|   |   |--- weights: [54.00, 53.00] class: 0
|   |--- income_lakh >  5.25
|   |   |--- weights: [137.00, 27.00] class: 0
|--- missed_emis >  1.50
|   |--- income_lakh <= 7.45
|   |   |--- weights: [11.00, 49.00] class: 1
|   |--- income_lakh >  7.45
|   |   |--- weights: [11.00, 8.00] class: 0

training accuracy: 0.717
validation accuracy: 0.747
```

Read it from the top. The first question is `missed_emis <= 1.50`: borrowers who missed 0 or 1 EMIs go to the first block (the lines indented under it), and those who missed 2 or more go to the second block. The root is the same question for everyone; the questions below it can differ. The class printed after `class:` is the leaf's prediction (0 = repaid, 1 = default). A leaf like `[11.00, 49.00]` means 11 training borrowers repaid and 49 defaulted there, so the tree predicts default.

(The line `missed_emis <= 1.50` looks odd because missed EMIs are whole numbers; the tree places the cut halfway between two values it saw, 1 and 2.)

### Step 4 -- trace two borrowers by hand
Follow the printed tree for these two borrowers with your finger, then run the cell to see whether scikit-learn agrees.

- Borrower A: income 7.0 lakh, loan 9.0 lakh, missed 0 EMIs.
- Borrower B: income 5.0 lakh, loan 6.0 lakh, missed 3 EMIs.

```python
two = pd.DataFrame({"income_lakh": [7.0, 5.0], "loan_lakh": [9.0, 6.0], "missed_emis": [0, 3]})
print(two)
print("predicted class:", small_tree.predict(two))
print("predicted [repaid, default] probabilities:")
print(small_tree.predict_proba(two).round(3))
```

```text
   income_lakh  loan_lakh  missed_emis
0          7.0        9.0            0
1          5.0        6.0            3
predicted class: [0 1]
predicted [repaid, default] probabilities:
[[0.835 0.165]
 [0.183 0.817]]
```

By hand: A missed 0 EMIs, which is at most 1.5, so go to the first block. A's income is 7.0, above 5.25, so A is in the leaf `[137, 27]` and the class is 0 (repaid). B missed 3 EMIs, more than 1.5, so go to the second block. B's income, 5.0, is at most 7.45, so B is in the leaf `[11, 49]` and the class is 1 (default).

`predict_proba` gives the share of each class among the training borrowers in the leaf. For B that is 49 of 60, which is 0.817. A tree therefore gives *probabilities* too, but only as coarse as its leaves are big.

### Step 5 -- draw the tree
`plot_tree` draws the same tree as boxes. The text printout above is the screen-reader-friendly version of this picture; both show the same questions. Each box shows the question, the Gini impurity (`gini`), the number of training borrowers (`samples`), their class counts (`value`) and the majority class.

```python
fig, ax = plt.subplots(figsize=(9, 5))
plot_tree(small_tree, feature_names=list(X.columns), class_names=["repaid", "default"], filled=False, ax=ax, fontsize=8)
plt.show()
```

Leaves are the boxes with no question. Notice that the top box shows `gini = 0.476`: the borrowers in the training data are quite mixed, and each question should lower that.

### Step 6 -- how the tree picks a question (Gini by counting)
Start with the root group: 213 borrowers repaid and 137 defaulted, 350 in all. The share of each class is its count divided by 350. The Gini impurity is **one minus the sum of the squared shares** (the formula is in the next section). With two classes:

```python
n = 213 + 137
share_repaid = 213 / n
share_default = 137 / n
print("shares:", round(share_repaid, 3), round(share_default, 3))
print("Gini of the root group:", round(1 - share_repaid**2 - share_default**2, 3))
```

```text
shares: 0.609 0.391
Gini of the root group: 0.476
```

That matches the `gini = 0.476` in the picture. Now the key idea: to judge a question, look at the two groups it creates, and average their impurities **weighted by group size**. A stump is a tree with one question (`max_depth=1`). We fit one stump per feature and read the impurities from the fitted tree (`tree_.impurity` for the nodes, `tree_.n_node_samples` for their sizes):


```python
for col in X.columns:
    stump = DecisionTreeClassifier(max_depth=1, random_state=0).fit(X_train[[col]], y_train)
    t = stump.tree_
    left_n, right_n = t.n_node_samples[1], t.n_node_samples[2]
    weighted = (left_n * t.impurity[1] + right_n * t.impurity[2]) / t.n_node_samples[0]
    print(f"{col:12s} cut at {t.threshold[0]:6.2f}   groups of {left_n:3d} and {right_n:3d}   weighted Gini after the split: {weighted:.3f}")
```

```text
income_lakh  cut at   5.25   groups of 143 and 207   weighted Gini after the split: 0.423
loan_lakh    cut at  14.35   groups of 339 and  11   weighted Gini after the split: 0.459
missed_emis  cut at   1.50   groups of 271 and  79   weighted Gini after the split: 0.413
```

The root group scored 0.476. All three questions lower it, and the lowest weighted Gini is **missed_emis**, at 0.413. That is why `missed_emis <= 1.5` is the root of the tree. For each feature the tree also tries many cut points and keeps the best one; this is the *greedy* part: it picks the best question *now* and never goes back to reconsider.

### Step 7 -- let the tree grow: overfitting
What if we allow any depth? A tree with `max_depth=None` keeps splitting until every leaf is pure. Compare training and validation accuracy as the depth limit grows. `get_n_leaves()` counts the leaves (the final answers).

```python
print("depth  leaves  train acc  validation acc")
for depth in [1, 2, 3, 4, 5, 6, 8, None]:
    tree = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_train, y_train)
    print(f"{str(depth):>5}  {tree.get_n_leaves():6d}  {tree.score(X_train, y_train):9.3f}  {tree.score(X_val, y_val):14.3f}")
```

```text
depth  leaves  train acc  validation acc
    1       2      0.709           0.740
    2       4      0.717           0.747
    3       8      0.757           0.787
    4      15      0.783           0.787
    5      25      0.794           0.780
    6      37      0.823           0.780
    8      61      0.871           0.740
 None     108      1.000           0.667
```

Training accuracy only rises: with no limit the tree reaches **1.000**, because it has 108 leaves for 350 borrowers and has memorised them. Validation accuracy does not follow: it peaks at 0.787 for depth 3 and depth 4 and then falls to **0.667** for the unlimited tree. The gap between the two columns is the sign of **overfitting**: the model learned the quirks of the training borrowers, not just the pattern.

To pick a depth, choose the one with the best validation accuracy, and when two depths tie (3 and 4 here), prefer the simpler one (depth 3). The validation set has only 150 borrowers, so the numbers wobble a little: do not read much into differences of one or two borrowers.

### Step 8 -- another brake: a minimum leaf size
`min_samples_leaf=k` forbids any leaf with fewer than k training borrowers. It stops the tree from carving tiny groups.

```python
print("min_samples_leaf  leaves  train acc  validation acc")
for k in [1, 5, 10, 20]:
    tree = DecisionTreeClassifier(min_samples_leaf=k, random_state=0).fit(X_train, y_train)
    print(f"{k:16d}  {tree.get_n_leaves():6d}  {tree.score(X_train, y_train):9.3f}  {tree.score(X_val, y_val):14.3f}")
```

```text
min_samples_leaf  leaves  train acc  validation acc
               1     108      1.000           0.667
               5      43      0.837           0.693
              10      25      0.786           0.800
              20      14      0.760           0.807
```

Bigger minimum leaves mean fewer leaves, lower training accuracy and, here, better validation accuracy. `max_depth` and `min_samples_leaf` are two different ways to keep the tree small; you can use either or both.

### Step 9 -- trees do not need scaling
Distance-based models (M04-L06) are thrown off by features with big numbers. A tree only asks "is this feature below a cut?", so the size of the numbers does not matter. Test it: write the income in rupees instead of lakh rupees (multiply by 100,000), fit again, and compare the predictions.

```python
X_train_rupees = X_train.copy()
X_val_rupees = X_val.copy()
X_train_rupees["income_lakh"] = X_train_rupees["income_lakh"] * 100000
X_val_rupees["income_lakh"] = X_val_rupees["income_lakh"] * 100000

tree_lakh = DecisionTreeClassifier(max_depth=3, random_state=0).fit(X_train, y_train)
tree_rupees = DecisionTreeClassifier(max_depth=3, random_state=0).fit(X_train_rupees, y_train)
print("same predictions on validation:", np.array_equal(tree_lakh.predict(X_val), tree_rupees.predict(X_val_rupees)))
print("income cut in lakh:  ", tree_lakh.tree_.threshold[1])
print("income cut in rupees:", tree_rupees.tree_.threshold[1])
```

```text
same predictions on validation: True
income cut in lakh:   5.25
income cut in rupees: 525000.0
```

The predictions are identical; only the cut moved with the units (5.25 lakh is 525,000 rupees). So you do not need to standardise features for a tree.

### Step 10 -- a tree can change a lot when the data changes
Fit the same two-level tree on three different random halves of the training borrowers, and look at the first question each one asks.

```python
for seed in [1, 2, 3]:
    rows = np.random.default_rng(seed).choice(len(X_train), size=len(X_train) // 2, replace=False)
    half_tree = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X_train.iloc[rows], y_train.iloc[rows])
    root = X.columns[half_tree.tree_.feature[0]]
    print(f"half {seed}: first question is {root} <= {half_tree.tree_.threshold[0]:.2f}; validation accuracy {half_tree.score(X_val, y_val):.3f}")

deep = DecisionTreeClassifier(max_depth=3, random_state=0).fit(X_train, y_train)
print("feature importances (share of the total impurity decrease):")
for name, value in zip(X.columns, deep.feature_importances_):
    print(f"{name:12s} {value:.3f}")
```

```text
half 1: first question is income_lakh <= 5.25; validation accuracy 0.687
half 2: first question is income_lakh <= 5.45; validation accuracy 0.653
half 3: first question is income_lakh <= 6.75; validation accuracy 0.733
feature importances (share of the total impurity decrease):
income_lakh  0.466
loan_lakh    0.107
missed_emis  0.427
```

On the full training data the root asked about missed EMIs. On each half it asked about **income** instead, with a different cut each time. The two features score almost the same (Step 6: 0.413 against 0.423), so a small change in the data flips the winner. This is why a single tree is called **unstable**, and why many trees are averaged in a random forest (M05-L02).

Importances add up to 1; each is the share of all impurity decrease that came from questions about that feature. They show that the root question is not the whole story: with a tree of depth 3, `income_lakh` (0.466) and `missed_emis` (0.427) matter about equally, and `loan_lakh` contributes 0.107.

### The formula, and the controls, in one place
For a group with class shares p1, p2, ... (the count of each class divided by the group size):

**Gini = 1 - (p1^2 + p2^2 + ...)**

It is 0 when one share is 1 (a pure group), and it grows as the classes mix. A split of a group of n borrowers into a left group (n_L borrowers) and a right group (n_R) is scored by the **weighted impurity** (n_L / n) x Gini_L + (n_R / n) x Gini_R. The tree picks, over all features and cut points, the split with the lowest weighted impurity; the drop from the parent's impurity is the **impurity decrease**. Another measure, *entropy*, is available (`criterion="entropy"`); it behaves very similarly and we do not compute it here.

The controls that stop growth are `max_depth` (most questions on a path), `min_samples_leaf` (fewest borrowers in a leaf) and others listed in the scikit-learn guide. A tree can also predict a *number* (`DecisionTreeRegressor`: the leaf predicts the average of its training values); we do not cover that here. **Choose the control values on a validation set, never on the test set**: if you pick the depth that scores best on the test set, the test score is no longer an honest estimate, because the test set helped to choose the model.

## Exercises
Do these in the notebook (option 3 above): the exercises need the libraries, so they do not run in the in-browser runner. Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, or it stopped with an error before it finished. When your answer is right, the check prints `Correct!`.

### Warm-up

**Write the Gini impurity function.** Write a function `gini(counts)` that takes a list of class counts (for example `[30, 10]` means 30 borrowers of one class and 10 of the other) and returns the Gini impurity of that group. It must work for any number of classes, including three. Use only the counts that are given; do not type any of the results. Think first: what is the share of each class, and what is one minus the sum of the squared shares?

### Practice

**Read a printed iris tree.** The starter fits a tree with `max_depth=2` on all 150 flowers of the bundled iris data (three species, 0, 1 and 2, described by four measurements) and prints it with `export_text`. Read the printed tree, then set:

- `root_feature`: the name of the feature asked about in the first question (text, as printed)
- `traced_class`: the class you get by following the printed questions by hand for the flower `flower` (a whole number, 0, 1 or 2)
- `predicted_class`: the class the fitted model predicts for the same flower, from the model itself (a whole number)

Think first: you can read the root off the printout, or look it up from the fitted model (Step 10 shows one way). Use the model for `predicted_class`; do not type it.

### Challenge

**Choose the depth on validation, use the test set once.** A diagnostic tool is built on the bundled breast-cancer measurements (569 tumours, 30 features; class 0 is malignant and 1 is benign). This is a teaching example about model selection, **not medical advice**. The starter has already split the data three ways: a test set that you must touch only once, and train and validation parts. Do four things:

1. For each depth in `depths` (1 to 10, then `None`), fit a `DecisionTreeClassifier(max_depth=depth, random_state=0)` on the **training** part and store its **validation** accuracy in the dictionary `val_acc` (key: the depth).
2. Store in `train_acc_unlimited` the **training** accuracy of the tree with no depth limit.
3. Set `best_depth` to the depth with the highest validation accuracy. If two depths tie, keep the one that comes first in `depths`.
4. Fit the tree with `best_depth` on the training part (or reuse it) and call the helper `test_accuracy(model)` **exactly once** for it. Store the result in `test_acc`. The helper counts its calls; the check looks at the count.

Think first: which accuracy decides the depth, and which one may only be looked at after the choice is made? Use the variables; do not type the answers.

## Common mistakes

### Trusting 100% training accuracy
**What happens:** a tree with no limits scores 1.000 on the training data and you think the model is excellent. **Why:** it has memorised the training rows (Step 7: 108 leaves for 350 borrowers). **Fix:** always judge on borrowers the tree has not seen, and compare the two scores; a big gap means overfitting.

### Choosing the depth by looking at the test set
**What happens:** you try several depths, report the one with the best test accuracy, and call that the model's accuracy. **Why:** the test set helped to choose the model, so the score is optimistic. **Fix:** choose settings on a validation split and look at the test set once, at the end (the challenge shows how).

### Standardising features for a tree
**What happens:** you spend time scaling features before a decision tree. **Why:** a tree compares one feature with one cut, so changing the units changes only the cut values, not the predictions (Step 9). **Fix:** skip scaling for trees. (Scaling does matter for distance-based models such as KNN, next lesson.)

### Reading the first question as the only important feature
**What happens:** "the root asks about missed EMIs, so only missed EMIs matter". **Why:** the root is just the best first cut; deeper questions use other features, and in Step 10 income was almost as useful. **Fix:** look at the whole printed tree and at the feature importances, and remember they describe this model on this data, not cause and effect.

### Expecting a stable tree
**What happens:** you refit on slightly different data and the tree looks completely different, so you think something is broken. **Why:** trees choose greedily, and near-ties flip (Step 10). **Fix:** treat one tree as one possible checklist; limit its depth, and in M05-L02 you will average many trees.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Here is a printed decision tree for loan decisions. Which prediction does it give for a borrower with 3 missed EMIs, income 9 lakh and loan 12 lakh?

```text
|--- missed_emis <= 2.00
|   |--- income_lakh <= 4.00
|   |   |--- class: review
|   |--- income_lakh >  4.00
|   |   |--- class: approve
|--- missed_emis >  2.00
|   |--- loan_lakh <= 8.00
|   |   |--- class: review
|   |--- loan_lakh >  8.00
|   |   |--- class: reject
```

- **A.** approve
- **B.** review
- **C.** reject
- **D.** It cannot be told without the borrower's age

<details><summary>Show answer</summary>

**Answer:** C. reject

Start at the root: 3 missed EMIs is more than 2, so take the lower block. There the question is about the loan: 12 is more than 8, so the path ends in the leaf class: reject. The income was not asked about on this path, and age is not a feature of this tree.

</details>

**Question 2.** A group has 4 borrowers who repaid and 1 who defaulted. What does this code print?

```python
counts = [4, 1]
total = sum(counts)
shares = [c / total for c in counts]
print(round(1 - sum(s ** 2 for s in shares), 3))
```

<details><summary>Show answer</summary>

**Answer:** `0.32`

The shares are 0.8 and 0.2. The squares are 0.64 and 0.04, which add to 0.68, and 1 - 0.68 = 0.32 (rounded to 3 decimals, Python shows 0.32). The group is quite pure, so the impurity is well below 0.5.

</details>

**Question 3.** A tree can ask one of two questions about a group of 100 borrowers. Split P divides them into two groups that are each 50% repaid and 50% defaulted. Split Q divides them into one group of all-repaid borrowers and one group of all-defaulted borrowers. Which split will the tree prefer, and why?

- **A.** Split P, because its two groups are the same size as each other
- **B.** Split Q, because its weighted Gini impurity is lower (0 against 0.5)
- **C.** Split Q, because it makes more groups of repaid borrowers
- **D.** Neither: a tree prefers the question that was asked first

<details><summary>Show answer</summary>

**Answer:** B. Split Q, because its weighted Gini impurity is lower (0 against 0.5)

A tree picks the split with the lowest weighted impurity. Pure groups have impurity 0, while 50/50 groups have the maximum, 0.5, so Split Q is far better; Split P has not helped at all. The sizes of the groups matter only for the weighting, and a tree has no order of preference for questions.

</details>

**Question 4.** Made-up numbers: a tree with no depth limit scores 1.00 on the training data and 0.88 on validation data. A tree limited to depth 4 scores 0.95 on training and 0.93 on validation. Which tree do you choose, and why?

- **A.** The unlimited tree, because its training accuracy is perfect
- **B.** The depth-4 tree, because it has the higher validation accuracy and a smaller gap, so it overfits less
- **C.** The unlimited tree, because 0.88 is close to 0.93
- **D.** Neither: only the test set can tell

<details><summary>Show answer</summary>

**Answer:** B. The depth-4 tree, because it has the higher validation accuracy and a smaller gap, so it overfits less

Choose by validation accuracy: 0.93 beats 0.88. The unlimited tree's perfect training score is a warning sign (memorising), not a strength. The test set is kept for the final report, not for this choice.

</details>

**Question 5.** True or false: before fitting a decision tree you should standardise the features, otherwise features with large numbers will dominate.

<details><summary>Show answer</summary>

**Answer:** False

A tree compares one feature at a time with a cut value, so rescaling a feature only moves the cut and gives the same predictions. Standardising matters for models that mix features in a distance or a weighted sum, such as KNN or logistic regression with regularisation.

</details>

## Go deeper
- [scikit-learn User Guide 1.10: Decision Trees](https://scikit-learn.org/stable/modules/tree.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. The first sections describe classification trees, the Gini and entropy criteria and the tips for avoiding overfitting. Later sections cover algorithm details and extras (regression trees, multi-output) that you can skip for now.
- [scikit-learn example: Understanding the decision tree structure](https://scikit-learn.org/stable/auto_examples/tree/plot_unveil_tree_structure.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. Shows how to read a fitted tree's internal arrays (`tree_.feature`, `tree_.threshold` and so on), which you used a little in this lesson. It is code-heavy, so treat it as a reference to come back to.
- Data credit: the Breast Cancer Wisconsin (Diagnostic) data (scikit-learn `load_breast_cancer`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).
- Data credit: the Iris data (scikit-learn `load_iris`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).
