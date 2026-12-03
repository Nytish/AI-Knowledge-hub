---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M03-L05"
title: "Train/validation/test splits and data leakage"
module: "M03"
objectives:
  - "You will be able to split a dataset reproducibly into training, validation and test sets with train_test_split (random_state, stratify) and explain the job of each set."
  - "You will be able to fit preprocessing (such as a scaler) on the training set only and apply it to the validation and test sets, and explain why fitting on all the data leaks information."
  - "You will be able to identify common sources of data leakage (a column that is only known after the outcome, duplicate rows across splits, using future data, preprocessing before splitting) and remove them from a workflow."
duration_minutes: 85
difficulty: intermediate
prerequisites: ["M03-L04"]
outcomes: ["OUT-M03-05", "OUT-M03-06"]
context_example: {region: global, description: "Predicting which subscribers of a mobile-data plan will cancel next month (churn) from usage, plan price, support calls and tenure; one column, 'cancellation_fee_paid', is only known after a customer has left."}
resources: ["RES-SKLEARN-TRAIN-TEST-SPLIT", "RES-SKLEARN-PITFALLS"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Train/validation/test splits and data leakage

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m03-statistics-visualisation-ml-workflow/m03-l05-train-validation-test-splits-and-data-leakage/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 85 minutes (less if you only read). Prerequisites: M03-L04 (scaling and feature engineering), which builds on M02 (pandas).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only. This lesson needs libraries (NumPy, pandas and scikit-learn), so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account; NumPy, pandas and scikit-learn are preinstalled), or download it and run it in Jupyter on your own computer (needs Python, NumPy, pandas and scikit-learn). It runs on any CPU in a few seconds and downloads nothing. All data in this lesson are invented and generated inside the notebook.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

**A note on the model.** The examples use scikit-learn's `LogisticRegression`, a model that learns to predict yes/no answers. You will learn how this model works in M04; here it is a tool. All you need is three actions: `fit` (learn from training rows), `predict` (give answers for new rows) and `score` (the share of answers that are right, called *accuracy*).

## Learning goals
By the end of this lesson:
1. You will be able to split a dataset reproducibly into training, validation and test sets with train_test_split (random_state, stratify) and explain the job of each set.
2. You will be able to fit preprocessing (such as a scaler) on the training set only and apply it to the validation and test sets, and explain why fitting on all the data leaks information.
3. You will be able to identify common sources of data leakage (a column that is only known after the outcome, duplicate rows across splits, using future data, preprocessing before splitting) and remove them from a workflow.

## Why it matters
A mobile-data company wants to know in advance which subscribers will cancel next month, so that it can offer them a better plan. A data team builds a model from usage, plan price, support calls and tenure, and reports: "99 percent of predictions are right." The company is delighted. After launch, the model is right far less often.

What went wrong? One column in the team's table was `cancellation_fee_paid`. Only customers who have already left pay a cancellation fee, so the column quietly told the model the answer. This mistake is called **data leakage**: information that will not be available when the model is really used slips into the data it learns from, or into the data used to judge it. The score looks wonderful and means nothing.

Every machine-learning project has to avoid this. The tools are simple: split the data into separate sets with separate jobs, learn from the training rows only, and ask of every column: "would I know this when I need the prediction?"

## Intuition first
Think of a student preparing for an exam.

- **Practice questions** are the **training set**. The student learns from them. Scoring well on them proves little: the student may just have memorised them.
- A **mock exam** is the **validation set**. The student sits it, sees the result, and decides what to change (study more algebra, switch the revision method). The mock exam may be used many times.
- The **final exam** is the **test set**. It is sat once, at the end. If the student has seen the final questions in advance, a high mark no longer measures learning.

In machine learning, the model is the student. The training set is the data it learns from. The validation set is where *you* compare choices (for example, which way of scaling the numbers works better). The test set is kept locked away and used once, to report an honest final score. If you use the test set to make choices, it quietly becomes a second validation set, and you have no honest final check left.

![One bar cut into a large training part, a dotted validation part and a cross-hatched test part; below it a time arrow with months 1 to 9 for training and months 10 to 12 for testing.](splits.svg)

**Text description of the diagram.** The top bar stands for all rows of a table. It is cut from left to right into three parts: a large plain **training** part (about 70 percent, "learn from it"), a dotted **validation** part (about 15 percent, "choose settings with it") and a cross-hatched **test** part (about 15 percent, "final check, used once"). Every row belongs to exactly one part. The lower picture is a time arrow from month 1 to month 12. A plain bar covers months 1 to 9 ("train on the past"); a cross-hatched bar covers months 10 to 12 ("test on the later months"). Parts are told apart by pattern and by words, not by colour.

Leakage is any way the final exam sneaks into the practice. This lesson shows four of them: preprocessing before splitting, a column known only after the outcome, the same row in two sets, and using the future.

## Worked example
The notebook contains the same steps. The output under each block is what the code really printed. The data are invented: `churn` has 1 000 subscribers with `usage_gb`, `plan_price`, `support_calls`, `tenure_months`, `cancellation_fee_paid` and the answer `churn` (1 means the customer cancelled the next month). About a third of them churn. The notebook's setup cell also defines `fit_and_score`: it scales the numbers using the training rows only, fits a `LogisticRegression` and returns the accuracy on the validation rows.

### Step 1 -- a score that is too good
We cut `churn` once into training rows (the model learns from them) and validation rows (we measure on them), then score the model twice: with and without the fee column.

```python
train_h, val_h = train_test_split(churn, test_size=0.30, random_state=0)
print("rows:", len(train_h), "training,", len(val_h), "validation")
print("always guessing 'stays' scores :", round(1 - val_h["churn"].mean(), 3))
print("model, all columns             :", round(fit_and_score(train_h, val_h, FEATURES + ["cancellation_fee_paid"]), 3))
print("model, without the fee column  :", round(fit_and_score(train_h, val_h, FEATURES), 3))
```

```text
rows: 700 training, 300 validation
always guessing 'stays' scores : 0.653
model, all columns             : 0.987
model, without the fee column  : 0.767
```

"Always guess stays" needs no model and already scores 0.653, so that is the score to beat. The honest model reaches 0.767. The model with the fee column reaches 0.987, almost perfect. That is not a better model; it is a model that was handed the answer. **A suspiciously high score is a reason to look for leakage, not a reason to celebrate.**

### Step 2 -- three sets, two calls
`train_test_split` cuts a table into two parts. To get three sets, call it twice: first cut off the part that will be shared between validation and test, then cut that part in two.

```python
train, rest = train_test_split(churn, test_size=0.30, random_state=42, stratify=churn["churn"])
val, test = train_test_split(rest, test_size=0.50, random_state=42, stratify=rest["churn"])
print("sizes:", len(train), len(val), len(test))
print("overall churn rate:", round(churn["churn"].mean(), 3))
for name, part in [("train", train), ("validation", val), ("test", test)]:
    print(f"{name:<10} rows={len(part):4d}  churn rate={part['churn'].mean():.3f}")
```

```text
sizes: 700 150 150
overall churn rate: 0.321
train      rows= 700  churn rate=0.321
validation rows= 150  churn rate=0.320
test       rows= 150  churn rate=0.320
```

Two arguments matter:

- `stratify=` takes the column that holds the answer, when the answer is a category such as yes/no. It makes every part keep the same share of each answer. Here each part has a churn rate close to the overall 0.321. Without it, a small part can by chance contain too few churners.
- `random_state=` is a number that fixes the random shuffle. With the same number you get the same split every time, so your results are repeatable. Another number gives a different, equally valid split. It does not make a split *better*.

```python
items = np.arange(10)
for seed in [42, 42, 7]:
    _, picked = train_test_split(items, test_size=0.3, random_state=seed)
    print("random_state", seed, "-> test items", sorted(picked.tolist()))
```

```text
random_state 42 -> test items [1, 5, 8]
random_state 42 -> test items [1, 5, 8]
random_state 7 -> test items [0, 5, 8]
```

### Step 3 -- fit the scaler on the training rows only
In M03-L04 you met the pattern *fit, then transform*. A scaler's `fit` learns numbers from data (a mean and a spread). If it learns them from **all** rows, the validation and test rows have already influenced how every row is scaled, so they are no longer fully unseen. Here are ten invented weekly data-use values (in GB) of one customer, in time order; the last two weeks are much higher. The first eight rows are the training rows and the last two are the test rows.

```python
use_gb = np.array([[12.0], [15.0], [11.0], [14.0], [13.0], [16.0], [12.0], [15.0], [40.0], [44.0]])
use_train, use_test = use_gb[:8], use_gb[8:]

leaky = StandardScaler().fit(use_gb)         # looked at all 10 values, including the test rows
honest = StandardScaler().fit(use_train)     # looked at the 8 training values only
print("mean the leaky scaler learned :", leaky.mean_.round(2))
print("mean the honest scaler learned:", honest.mean_.round(2))
print("test rows scaled, leaky       :", leaky.transform(use_test).ravel().round(2))
print("test rows scaled, honest      :", honest.transform(use_test).ravel().round(2))
```

```text
mean the leaky scaler learned : [19.2]
mean the honest scaler learned: [13.5]
test rows scaled, leaky       : [1.8  2.15]
test rows scaled, honest      : [15.98 18.39]
```

The leaky scaler's mean (19.2) is pulled up by the two large test values, so those values look only moderately high (1.8 and 2.15 standard deviations above the mean). The honest scaler never saw them: for it, the same weeks are about 16 and 18 standard deviations above the training mean, which is the truth about how unusual they are. This is exactly the situation a real model faces with new data. The leak in this toy case is large because the data are made so; with real data the effect of scaling on all rows is often small. But the habit protects you from big leaks in steps such as filling in missing values or choosing columns, so use it every time:

1. **Split first.**
2. **Fit** every learning step (scaler, imputer, encoder) on the **training rows only**.
3. **Transform** the training, validation and test rows with those learned numbers. Never fit again on validation or test rows.

### Step 4 -- other leaks
**A column known only after the outcome (target leakage).** The table below counts customers by whether a fee was paid and whether they churned.

```python
print(pd.crosstab(churn["cancellation_fee_paid"] > 0, churn["churn"],
                  rownames=["fee paid?"], colnames=["churned"]))
```

```text
churned      0    1
fee paid?          
False      679   11
True         0  310
```

Nobody who stayed paid a fee, and nearly everyone who left did. When a single column almost equals the answer, ask whether you would have that value at the moment you need the prediction. A fee is paid *because* the customer left, so it cannot be used to predict leaving. The fix is to remove the column.

**The same row in two sets (duplicates).** Suppose 40 rows were copied into `churn_dup` by mistake (an export that ran twice for some customers). After a random split, a copy of a validation row can sit in the training set, so the validation row is not new to the model.

```python
train_d, val_d = train_test_split(churn_dup, test_size=0.25, random_state=0)
shared = val_d.merge(train_d.drop_duplicates(), how="inner")     # rows that are equal in every column
print("rows in churn_dup:", len(churn_dup))
print("validation rows that also sit in the training set:", len(shared))

once = churn_dup.drop_duplicates()                               # remove copies BEFORE splitting
train_o, val_o = train_test_split(once, test_size=0.25, random_state=0)
print("rows after drop_duplicates:", len(once))
print("validation rows that also sit in the training set:", len(val_o.merge(train_o, how="inner")))
```

```text
rows in churn_dup: 1040
validation rows that also sit in the training set: 15
rows after drop_duplicates: 1000
validation rows that also sit in the training set: 0
```

Fifteen of the validation rows were already in the training set. `drop_duplicates()` removes rows that are copies, and it must run **before** the split. A model that memorises its training rows would score unfairly well on such rows; a simple model like the one here is less affected, but the counts show the problem. (The same idea applies to the same *customer* appearing in several rows.)

**Using the future.** Suppose each row is one customer in one month, so the data have a time order. In real use we predict the future from the past. A random split lets the model train on months that come *after* some of its test months.

```python
rand_train, rand_test = train_test_split(recharge, test_size=0.25, random_state=0)
print("random split:     train months", rand_train["month"].min(), "to", rand_train["month"].max(),
      "| test months", rand_test["month"].min(), "to", rand_test["month"].max())

time_train = recharge[recharge["month"] <= 9]
time_test = recharge[recharge["month"] > 9]
print("time-based split: train months", time_train["month"].min(), "to", time_train["month"].max(),
      "| test months", time_test["month"].min(), "to", time_test["month"].max())
print("rows:", len(time_train), "train,", len(time_test), "test")
```

```text
random split:     train months 1 to 12 | test months 1 to 12
time-based split: train months 1 to 9 | test months 10 to 12
rows: 1800 train, 600 test
```

`recharge` holds invented monthly prepaid-recharge records for 200 customers over 12 months. With the random split, both sets cover all twelve months, so the model learns from months that come after some test months: the test does not imitate predicting the future. The time-based split trains on months 1 to 9 and tests on months 10 to 12, which is how the model will really be used. For data with a time order, use the time-based split.

**A four-question leakage checklist.** Before you trust a score, ask:

1. Would I know this value at the moment I need the prediction?
2. Did I split *before* every step that learns from data (scaler, imputer, choosing columns)?
3. Can the same row, or the same customer, be in more than one set?
4. If the rows have a time order, does the test set come after the training set?

## Exercises
Do these in the notebook (option 3 above): the in-browser runner is not available for this lesson. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:` and tells you what to look at. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: run the cells above first, including the setup cell. When your answer is right, the check prints `Correct!`.

### Warm-up
**Split into train, validation and test.** Split the table `churn` into a **training set of 600 rows, a validation set of 200 rows and a test set of 200 rows** with two calls to `train_test_split`. Use `random_state=0` and `stratify` on the `churn` column in both calls. Name the three tables `train_df`, `val_df` and `test_df`. The check tests the sizes, that no row is in two sets, that every row is used, and that the churn rate in each set is within 0.02 of the overall rate.

### Practice
**Fit the scaler on the training rows only.** The starter gives you a 70/15/15 split of the four feature columns: `X_train`, `X_val`, `X_test`. Create a `StandardScaler` called `scaler`, let it learn from `X_train` only, and use it to make `X_train_s`, `X_val_s` and `X_test_s`. The check tests the numbers the scaler learned, that they differ from the leaky numbers learned from all rows, and the shapes and values of the three scaled parts.

### Challenge
**Find the leaks and measure their effect.** `challenge_table` is a second invented churn table. The task: predict at the **start** of a month whether a customer will cancel during that month. `support_calls` counts the calls in the *previous* month. The table has some rows that were copied by mistake and some columns that look useful. In the notebook:

1. Set `leaky_columns` to the columns that would not be known at the start of the month.
2. Remove the copied rows **before** splitting, giving `table_clean`.
3. Split `table_clean` 75/25 into `train_c` and `val_c` (`random_state=0`, stratified on `churn`).
4. Using the setup cell's `fit_and_score`, store the validation accuracy with every candidate column as `val_score_leaky` and without the leaky columns as `val_score_clean`.

The check tests the column list, that the cleaned table has no copies and that none are shared between the two parts, that your scores come from your split, and that the leaky score is higher. It prints the gap, which shows how much the leaks flatter the model. Do not type the scores; compute them.

## Common mistakes

### Using the test set to choose settings
**What happens:** you try three ways of scaling, pick the one with the best test score and report that score as the result. **Why it is wrong:** the choice was made by looking at the test rows, so the reported number is the best of three tries, not an honest estimate. **Fix:** compare the options on the **validation** set. Open the test set once, at the very end, for the single final number.

### Scaling or filling in values on the whole table before splitting
**What happens:** `StandardScaler().fit(everything)` runs first, then the split. **Why it is wrong:** the scaler's means and spreads were computed using rows that are later called validation or test, as in the toy example where the leaky mean was 19.2 and the honest mean 13.5. **Fix:** split first; fit on the training rows only; use `transform` on the rest.

### Celebrating a very high score
**What happens:** the model scores 0.987, as in Step 1, and the team stops checking. **Why it is wrong:** when the best model is far better than anything you expected, the likely explanation is leakage, such as a column that is only known after the outcome. **Fix:** compare against the "always guess the common answer" score, look at which columns matter most, and run the four-question checklist.

### Splitting time-ordered data at random
**What happens:** monthly records are shuffled and split, so the model trains on March and is tested on February. **Why it is wrong:** the model will never be asked about the past in real use. **Fix:** train on the earlier part and test on the later part.

### Expecting another random_state to give the same split
**What happens:** a colleague uses `random_state=7`, gets different numbers and thinks one of you made an error. **Why:** `random_state` fixes the shuffle, so the *same* number gives the *same* split, and a different number gives a different valid split (see the three outputs in Step 2). **Fix:** agree on one number and write it in the code. Do not search for the number that gives the best score; that is a form of using the test set to choose.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** You want to choose between two ways of scaling the features. Which set do you use to compare them?

- **A.** The training set
- **B.** The validation set
- **C.** The test set
- **D.** All three sets, averaged

<details><summary>Show answer</summary>

**Answer:** B. The validation set

The validation set is the one you may look at again and again while making choices. The training set is what the model learned from, so its score is too optimistic. The test set must stay unseen until the very end; if you use it to choose, it stops being an honest final check.

</details>

**Question 2.** What does this code print?

```python
import numpy as np
from sklearn.model_selection import train_test_split

rows = np.arange(50).reshape(-1, 1)
train_part, test_part = train_test_split(rows, test_size=0.2, random_state=0)
print(len(train_part), len(test_part))
```

<details><summary>Show answer</summary>

**Answer:** `40 10`

test_size=0.2 sends 20 percent of the 50 rows, which is 10 rows, to the test part. The other 40 rows are the training part. random_state=0 only fixes which rows are picked; it does not change the sizes.

</details>

**Question 3.** A scaler is fitted on all 1 000 rows, and only then are the rows split into training, validation and test sets. What is wrong?

- **A.** Nothing; scaling never changes what a model learns
- **B.** The scaler's means and spreads were computed using rows that are later used for validation and test, so those rows influenced the preprocessing
- **C.** A scaler can only be fitted on 800 rows or fewer
- **D.** The scaler should have been fitted on the test set instead

<details><summary>Show answer</summary>

**Answer:** B. The scaler's means and spreads were computed using rows that are later used for validation and test, so those rows influenced the preprocessing

Fit on all the data means the validation and test rows helped decide the numbers used to scale every row. The test rows are then no longer fully unseen. The fix: split first, fit the scaler on the training rows only, and use transform on the other parts.

</details>

**Question 4.** You predict at the start of a month whether a customer will cancel during that month. Which of these columns leaks the answer?

- **A.** tenure in months at the start of the month
- **B.** number of support calls last month
- **C.** date the account was closed
- **D.** plan price at the start of the month

<details><summary>Show answer</summary>

**Answer:** C. date the account was closed

The closing date only exists after the customer has left, so it would not be known when the prediction is needed. The other three are known at the start of the month. A column that is only known after the outcome gives the model the answer.

</details>

**Question 5.** You have monthly sales records from 2021 to 2024 and want to forecast the future. Which split avoids using the future?

- **A.** A random 80/20 split of all months
- **B.** Train on 2021 to 2023 and test on 2024
- **C.** Train on 2024 and test on 2021 to 2023
- **D.** Shuffle the months, then split by position

<details><summary>Show answer</summary>

**Answer:** B. Train on 2021 to 2023 and test on 2024

Real forecasting always trains on the past and predicts the future, so the test rows must come after the training rows in time. A random split mixes later months into training. Training on 2024 and testing on earlier years runs time backwards.

</details>

## Go deeper
- [scikit-learn API reference: train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence, and we only link to it. Lists every argument (`test_size`, `random_state`, `shuffle`, `stratify`) with short examples. Read the parameter list after this lesson.
- [scikit-learn User Guide: Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html) -- scikit-learn developers; free public documentation under the BSD-3-Clause licence. Its section on data leakage covers preprocessing before splitting, and it introduces pipelines, which you will use in the next lesson (M03-L06). It is written for people who already train models, so read the leakage section first and skim the rest.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
