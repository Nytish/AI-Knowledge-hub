---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M04-L04"
title: "Logistic regression"
module: "M04"
objectives:
  - "You will be able to explain how the sigmoid turns a linear score into a probability between 0 and 1 and compute it by hand for a given score."
  - "You will be able to fit a LogisticRegression classifier inside a scaling Pipeline and obtain predicted probabilities with predict_proba and class labels with predict."
  - "You will be able to change the decision threshold, count how many positive cases are caught and falsely flagged, and interpret the sign of a coefficient."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M04-L03", "M00-L04"]
outcomes: ["OUT-M04-03"]
context_example: {region: india, description: "Loan default: predicting whether a borrower misses repayment, from annual income (lakh rupees), loan amount (lakh rupees) and number of missed EMIs last year (synthetic borrowers)."}
resources: ["RES-SKLEARN-LINEAR-MODELS", "RES-SKLEARN-LOGREG-API"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Logistic regression

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m04-supervised-learning/m04-l04-logistic-regression/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M04-L03 (gradient descent) and M00-L04 (probability). Recommended first: M03-L06 (pipelines), M03-L04 (scaling).*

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
1. You will be able to explain how the sigmoid turns a linear score into a probability between 0 and 1 and compute it by hand for a given score.
2. You will be able to fit a LogisticRegression classifier inside a scaling Pipeline and obtain predicted probabilities with predict_proba and class labels with predict.
3. You will be able to change the decision threshold, count how many positive cases are caught and falsely flagged, and interpret the sign of a coefficient.

## Why it matters
A lender does not only want a yes or no on each loan application. It wants a **risk score**: how likely is it that this borrower misses repayments? With a probability in hand, the lender can approve the safe ones, reject the risky ones and look closely at the ones in between. Sorting things into categories (default or not, spam or not, benign or malignant) is called **classification**, and **logistic regression** is the standard first classifier. It is the same linear idea as M04-L01 and M04-L02 with one new ingredient, the sigmoid, and it is trained by the downhill walk of M04-L03.

## Intuition first
Why not just use the straight-line model from M04-L01 on a 0/1 target? Because a line keeps going: for a very rich borrower it may predict -0.3 and for a very risky one 1.4, and a "probability" outside 0 to 1 is nonsense. We want a smooth S-shaped curve that flattens out near 0 on the left and near 1 on the right.

The recipe has three parts. First, compute a **score** exactly as in linear regression: a weighted sum of the features plus an intercept. A high score means "looks like a defaulter" and a low score means the opposite. Second, push the score through the **sigmoid**, an S-shaped function that squashes any number into the range 0 to 1, so that a score of 0 becomes 0.5. That is the predicted probability. Third, choose a **threshold**: flag the borrower as risky if the probability is above it. The same recipe fits a spam filter (score the words of an email, squash it, and move the spam threshold up or down until you are happy with how many good emails end up in the spam folder).

![The S-shaped sigmoid curve: scores from -6 to 6 on the horizontal axis give probabilities from near 0 to near 1, passing through 0.5 at a score of 0.](sigmoid-curve.svg)

**Text description of the diagram.** A smooth S-shaped curve. The horizontal axis is the score from -6 to 6 and the vertical axis is the probability from 0 to 1. The curve starts near 0 on the left, crosses 0.5 at a score of 0 and ends near 1 on the right. A dashed horizontal line at 0.5 is labelled "threshold 0.5". Two circles mark a score of -3 (probability about 0.05, labelled low risk) and a score of +3 (probability about 0.95, labelled high risk).

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed; the loan data is made up by code with a fixed seed, so you get exactly these numbers. The exercises use other borrowers and the breast-cancer data.

### Setup (first notebook cell)
The notebook's first cell loads the libraries and defines the helper that makes the made-up borrowers. Readers of this page need it to follow the steps below:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.special import expit        # a ready-made sigmoid
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

def make_loans(seed, n, base, per_income, per_loan, per_missed):
    """Made-up borrowers. The chance of default rises with the loan and with missed EMIs, falls with income.
    EMI = equated monthly instalment, the fixed amount repaid every month."""
    rng = np.random.default_rng(seed)
    income = rng.uniform(3, 25, n)          # annual income, lakh rupees
    loan = rng.uniform(1, 30, n)            # loan amount, lakh rupees
    missed = np.minimum(rng.poisson(0.7, n), 4)   # EMIs missed last year
    score = base + per_income * income + per_loan * loan + per_missed * missed
    chance = 1 / (1 + np.exp(-score))
    default = (rng.uniform(size=n) < chance).astype(int)
    return pd.DataFrame({"income_lakh": income, "loan_lakh": loan, "missed_emis": missed, "default": default})

features = ["income_lakh", "loan_lakh", "missed_emis"]
```

### Step 1 -- why a straight line is the wrong tool for yes/no
We make 800 borrowers for a made-up lender. The column `default` is 1 if the borrower missed repayment and 0 if not, so the target is a yes/no answer, not a price. (An **EMI** is the equated monthly instalment a borrower repays.) What goes wrong if we use the linear regression of M04-L01 anyway?

```python
loans = make_loans(seed=11, n=800, base=-2.7, per_income=-0.13, per_loan=0.09, per_missed=1.2)
X = loans[features]
y = loans["default"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
print(f"share of defaults: {y.mean():.3f}")

line = LinearRegression().fit(X_train, y_train)
pred_line = line.predict(X_test)
print(f"line predictions run from {pred_line.min():.2f} to {pred_line.max():.2f}")
print(f"{int((pred_line < 0).sum())} of {len(pred_line)} test predictions are below 0")
```

```text
share of defaults: 0.156
line predictions run from -0.17 to 0.66
36 of 200 test predictions are below 0
```

A "probability" below 0 makes no sense, and so would one above 1. We need a model whose output is always between 0 and 1.

### Step 2 -- the sigmoid squashes any score into 0 to 1
Keep the idea of a **score**: a weighted sum of the features plus an intercept, exactly like linear regression. The score can be any number, positive or negative. Then pass it through the **sigmoid** function, which squashes any number into the range 0 to 1: very negative scores become near 0, very positive scores near 1, and a score of 0 becomes exactly 0.5. The result is read as a **probability** (a number between 0 and 1 for how likely the event is). In symbols: probability = 1 / (1 + e^(-score)), where e is the number 2.718... (`np.exp` in NumPy). By hand for a score of 1: e^(-1) is about 0.368, so the probability is 1 / (1 + 0.368), about 0.731. The table below uses scipy's ready-made sigmoid, `expit`; in the warm-up you write your own.

```python
for score in [-6, -3, -1, 0, 1, 3, 6]:
    print(f"score {score:3d} -> probability {expit(score):.4f}")
```

```text
score  -6 -> probability 0.0025
score  -3 -> probability 0.0474
score  -1 -> probability 0.2689
score   0 -> probability 0.5000
score   1 -> probability 0.7311
score   3 -> probability 0.9526
score   6 -> probability 0.9975
```

The picture above shows the same S-shaped curve. A score of +3 means a probability of about 0.95, a score of -3 about 0.05.

### Step 3 -- fit a model in a pipeline and get probabilities
`LogisticRegression` finds the weights. Its name is misleading: it is a **classifier**, not a regression. Because the weights are found by a downhill search (scikit-learn's default, lbfgs, is a faster relative of the gradient descent of M04-L03), the features should be on similar scales, so we put a `StandardScaler` before it in a `Pipeline` (M03-L06); the pipeline fits the scaler on the training part only. The model has two ways to answer: `predict_proba` returns the probabilities, one column per class (column 0 is "no default", column 1 is "default"), and `predict` returns the final yes/no label.

```python
model = Pipeline([("scale", StandardScaler()), ("logreg", LogisticRegression())])
model.fit(X_train, y_train)

proba = model.predict_proba(X_test)      # shape: (number of borrowers, 2)
labels = model.predict(X_test)           # 0 or 1
print("first five test borrowers:")
print("P(no default)  P(default)  predict()  actual")
for i in range(5):
    print(f"{proba[i, 0]:13.3f} {proba[i, 1]:11.3f} {labels[i]:9d} {y_test.iloc[i]:7d}")
```

```text
first five test borrowers:
P(no default)  P(default)  predict()  actual
        0.921       0.079         0       0
        0.785       0.215         0       0
        0.663       0.337         0       0
        0.696       0.304         0       0
        0.525       0.475         0       0
```

Each row of `proba` adds up to 1. `predict` is simply "1 if P(default) is above 0.5, else 0".

### Step 4 -- one probability by hand
Check that the pipeline really does *scale, weighted sum, sigmoid*. We take the first test borrower, scale the numbers with the fitted scaler, compute the score, and apply the sigmoid.

```python
scaler = model.named_steps["scale"]
logreg = model.named_steps["logreg"]
row = scaler.transform(X_test.iloc[[0]])[0]              # the borrower's scaled features
score = logreg.intercept_[0] + np.sum(logreg.coef_[0] * row)
print(f"score = {score:.3f}")
print(f"sigmoid(score) = {expit(score):.4f}")
print(f"predict_proba says {proba[0, 1]:.4f}")
```

```text
score = -2.453
sigmoid(score) = 0.0792
predict_proba says 0.0792
```

The two numbers agree. A predicted probability of, say, 0.8 does not mean "certainly defaults": it means that about 8 in 10 borrowers like this one would default, if the model's probabilities are well calibrated (trustworthy as probabilities), which is something to check, not to assume.

### Step 5 -- do the probabilities separate the two groups?
Compare the predicted probability of default for the borrowers who really defaulted and for those who did not.

```python
p_default = proba[:, 1]
print(f"average P(default), borrowers who did default:     {p_default[y_test.values == 1].mean():.3f}")
print(f"average P(default), borrowers who did not default: {p_default[y_test.values == 0].mean():.3f}")
# (the notebook also draws a histogram of these probabilities for each group)
```

```text
average P(default), borrowers who did default:     0.358
average P(default), borrowers who did not default: 0.104
```

The groups differ clearly, but they overlap: some borrowers who defaulted got a low probability and vice versa. That overlap is why the choice of threshold in the next step matters.

### Step 6 -- the threshold is a choice
`predict` uses 0.5 as the cut-off, but 0.5 is not a law. We can flag a borrower as "risky" whenever `P(default)` reaches any threshold we like. A lower threshold flags more borrowers: more real defaulters are **caught**, but more good borrowers are **falsely flagged** (a false alarm). Here are the counts for three thresholds on the test borrowers (there are 31 real defaulters among the 200 test borrowers).

```python
print("threshold  flagged  caught  false alarms")
for t in [0.5, 0.25, 0.1]:
    flagged = p_default >= t
    caught = int(np.sum(flagged & (y_test.values == 1)))
    false_alarms = int(np.sum(flagged & (y_test.values == 0)))
    print(f"{t:9.2f} {int(flagged.sum()):8d} {caught:7d} {false_alarms:13d}")
```

```text
threshold  flagged  caught  false alarms
     0.50       14       9             5
     0.25       41      19            22
     0.10       77      27            50
```

As the threshold falls, "caught" can only stay the same or go up, and so can "false alarms". Which threshold is right depends on the costs: if a missed defaulter costs far more than a rejected good customer, a lower threshold is sensible. (M04-L07 names these counts precisely, with precision and recall.)

### Step 7 -- the sign of a coefficient
After scaling, each coefficient says how the score changes when that feature rises by one standard deviation. A **positive** coefficient pushes the probability of default up; a **negative** one pushes it down. Because the features were scaled, the sizes are roughly comparable too.

```python
coef_table = pd.Series(logreg.coef_[0], index=features)
print(coef_table.round(2))
```

```text
income_lakh   -0.90
loan_lakh      0.67
missed_emis    1.06
dtype: float64
```

More income lowers the risk of default (negative), a bigger loan and more missed EMIs raise it (positive), as the recipe in `make_loans` intended. Without scaling, the sizes of coefficients in different units would not be comparable. By default `LogisticRegression` also shrinks the weights a little (this is called regularisation, controlled by a parameter `C`); we leave that setting alone here, and tuning it comes in M05-L04.

### Step 8 -- how the model learns, and a trap with the positive class
How does `LogisticRegression` find its weights? By the downhill idea of M04-L03, with a different loss. The **log loss** gives a small penalty for a confident right answer and a huge penalty for a confident wrong answer (saying 0.99 for a borrower who did not default). The slope of the log loss has the same shape as before: for each weight, the average of (predicted probability - actual 0/1) x the feature. We do not derive this here.

One more practical trap: which class is "positive" (the 1)? Scikit-learn's bundled breast-cancer data (569 patients' tumour measurements, used here as numbers only; it is a teaching example and not medical advice) has the surprising coding below.

```python
cancer = load_breast_cancer()
print("class names in order of the codes 0, 1:", cancer.target_names)
print("how many of each code:", np.bincount(cancer.target))
```

```text
class names in order of the codes 0, 1: ['malignant' 'benign']
how many of each code: [212 357]
```

`np.bincount` counts how many times each whole number 0, 1, 2, ... occurs.

Code 1 means **benign** (harmless), not malignant, and `predict_proba(...)[:, 1]` is the probability of benign. Always check what 1 stands for before you read a probability.

## Exercises
Do these in the notebook (option 3 above): the exercises need the libraries, so they do not run in the in-browser runner. Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, or it stopped with an error before it finished. When your answer is right, the check prints `Correct!`.

### Warm-up
**Write the sigmoid.** Complete `sigmoid(z)`: it takes a number or a NumPy array of scores and returns the probabilities, using the description in Step 2 (squash any score into 0 to 1; a score of 0 gives 0.5). Use `np.exp`.

### Practice
**A classifier with probabilities.** The starter loads scikit-learn's bundled breast-cancer data (a teaching example; this is not medical advice) and makes a stratified split (the two classes appear in the same proportions in train and test). Create:

- `model`: a `Pipeline` with a `StandardScaler` first and a `LogisticRegression` second, **fitted on the training part only**
- `proba`: the predicted probabilities for the test part, one row per patient and one column per class
- `accuracy`: the share of test patients whose predicted label equals the true label (a number from 0 to 1)

Use the model for everything; do not type numbers. Remember the trap at the end of the worked example: which class is code 1 here?

### Challenge
**Catch more defaulters.** The starter makes 1,000 made-up borrowers with `make_loans` and a stratified split (`X_train, X_test, y_train, y_test`; `features` lists the three columns). This time you build the model yourself. Do the following:

1. Fit a `Pipeline` of `StandardScaler` and `LogisticRegression` on the training part and store it in `model`.
2. `p_default`: the predicted probability of default (the probability of class 1) for each test borrower.
3. For the thresholds 0.5 and 0.3: `caught_05` and `false_05`, `caught_03` and `false_03`. A borrower is *flagged* if `p_default` is at least the threshold; *caught* counts flagged borrowers who really defaulted, and *false* counts flagged borrowers who did not.
4. `emi_coef`: the fitted coefficient of `missed_emis` in the scaled pipeline (a number). Is its sign what you expect?

Think first: lowering the threshold from 0.5 to 0.3 should change `caught` and `false` in which directions?

## Common mistakes

### Thinking logistic regression outputs a number to round
**What happens:** you treat the model as a regression whose output is rounded. **Why:** it is a classifier: its output is a probability (Step 3), made from a score by the sigmoid (Step 2). **Fix:** use `predict_proba` when you want the probability and `predict` for a label.

### Treating 0.5 as a law
**What happens:** you use `predict` and accept its flagged borrowers as the only option. **Why:** 0.5 is just a default cut-off. Moving it trades missed defaulters against false alarms (Step 6). **Fix:** decide the threshold from the cost of each mistake.

### Reading 0.8 as "certainly"
**What happens:** "the model says 0.8, so this borrower will default". **Why:** 0.8 means about 8 in 10 similar borrowers default, if the probabilities are well calibrated (Step 4). **Fix:** say "likely", and check calibration before relying on the numbers.

### Forgetting which class is the positive one
**What happens:** you read the class-1 probability as the probability of the disease. **Why:** in `load_breast_cancer`, 1 means benign (Step 8). **Fix:** print `target_names` before interpreting any probability.

### Comparing coefficient sizes without scaling
**What happens:** a feature in big units seems unimportant because its coefficient is tiny. **Why:** unscaled coefficients depend on the units (see also M04-L02). **Fix:** scale first, as the pipeline does, and then compare sizes roughly.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
import numpy as np
z = 0
print(1 / (1 + np.exp(-z)))
```

<details><summary>Show answer</summary>

**Answer:** `0.5`

This is the sigmoid of a score of 0. np.exp(0) is 1.0, so the result is 1 / (1 + 1) = 0.5: a score of 0 means "exactly as likely as not".

</details>

**Question 2.** Two borrowers get linear scores of +3 and -3 from the same model. Which one has the higher probability of default?

- **A.** The borrower with the score +3
- **B.** The borrower with the score -3
- **C.** Both have the same probability
- **D.** It depends on the threshold

<details><summary>Show answer</summary>

**Answer:** A. The borrower with the score +3

The sigmoid is increasing: a higher score always gives a higher probability. Roughly 0.95 for +3 and 0.05 for -3. The threshold decides who is flagged, not whose probability is higher.

</details>

**Question 3.** You want the probability that each borrower defaults. Which scikit-learn method gives it?

- **A.** predict, which returns the probabilities
- **B.** predict_proba, which returns one probability column per class
- **C.** score, which returns the probabilities
- **D.** fit_transform, which returns the probabilities

<details><summary>Show answer</summary>

**Answer:** B. predict_proba, which returns one probability column per class

`predict_proba` returns the probabilities, one column per class. `predict` returns only the final 0/1 labels (it applies the threshold 0.5 for you), and `score` returns a single number for the whole test set.

</details>

**Question 4.** A lender lowers the threshold for flagging a borrower from 0.5 to 0.3. What happens on the same test borrowers?

- **A.** Fewer real defaulters are caught and fewer good borrowers are flagged
- **B.** More real defaulters are caught, and more good borrowers are falsely flagged (it cannot be fewer of either)
- **C.** More real defaulters are caught and fewer good borrowers are flagged
- **D.** Nothing changes, because 0.5 is the correct threshold

<details><summary>Show answer</summary>

**Answer:** B. More real defaulters are caught, and more good borrowers are falsely flagged (it cannot be fewer of either)

Every borrower flagged at 0.5 is still flagged at 0.3, and some more are added. So the number caught and the number of false alarms can only stay the same or go up. Whether the trade is worth it depends on how costly each kind of mistake is.

</details>

**Question 5.** In scikit-learn's `load_breast_cancer`, what does target 1 mean?

- **A.** Malignant
- **B.** Benign
- **C.** Missing data
- **D.** The patient has the disease

<details><summary>Show answer</summary>

**Answer:** B. Benign

The class names are ['malignant', 'benign'] in the order of the codes 0 and 1, so 1 means benign. Probabilities in the column for class 1 are therefore the probability of benign. Always check which class is the positive one before you read the numbers.

</details>

## Go deeper
- [scikit-learn User Guide 1.1: Linear Models](https://scikit-learn.org/stable/modules/linear_model.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. Its section on logistic regression explains the model and its regularisation options. It is written for readers who know the maths and uses matrix notation, so read the first paragraphs of that section and skim the rest for now.
- [scikit-learn API reference: LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. The full list of settings (such as `C`) and methods (`predict`, `predict_proba`). A reference page, not a tutorial: use it to look things up.
- Data credit: the Breast Cancer Wisconsin (Diagnostic) data (scikit-learn `load_breast_cancer`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).
