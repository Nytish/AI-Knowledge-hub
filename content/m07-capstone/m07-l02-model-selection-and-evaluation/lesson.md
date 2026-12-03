---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M07-L02"
title: "Model selection and evaluation"
module: "M07"
objectives:
  - "You will be able to compare a baseline and at least two candidate models with cross-validation inside scikit-learn Pipelines, using the metric chosen in the project scope."
  - "You will be able to tune one hyperparameter with GridSearchCV on the training data and evaluate the chosen model on the untouched test set exactly once."
  - "You will be able to report results honestly with the mean and spread across folds, a confusion matrix, an analysis of typical errors and a limitations statement."
duration_minutes: 90
difficulty: intermediate
prerequisites: ["M07-L01"]
outcomes: ["OUT-M07-02", "OUT-M07-03"]
context_example: {region: global, description: "Choosing between a baseline, logistic regression and a random forest for the late-delivery project from M07-L01."}
resources: ["RES-SKLEARN-CROSS-VALIDATION", "RES-SKLEARN-GRID-SEARCH", "RES-SKLEARN-MODEL-EVAL"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Model selection and evaluation

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m07-capstone/m07-l02-model-selection-and-evaluation/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 90 minutes (less if you only read). Prerequisites: M07-L01 (scope, clean data and a seeded split). You also need scikit-learn estimators, metrics and cross-validation (M05-L01), tuning (M05-L04) and pipelines (M03-L06); each is explained again briefly below. This is the second lesson of the capstone project.*

## How to follow this lesson
Every lesson in this course can be followed in three ways. Choose the one that suits you. You can change your choice at any time.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Not available for this lesson: it needs libraries (pandas and scikit-learn), and the in-browser runner is for lessons that use only standard Python. For this lesson, use option 3.
3. **Run the full notebook (needed for the exercises).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python with NumPy, pandas and scikit-learn installed). Jupyter is free notebook software. Colab already has the libraries. The notebook runs in about half a minute on a normal CPU.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to compare a baseline and at least two candidate models with cross-validation inside scikit-learn Pipelines, using the metric chosen in the project scope.
2. You will be able to tune one hyperparameter with GridSearchCV on the training data and evaluate the chosen model on the untouched test set exactly once.
3. You will be able to report results honestly with the mean and spread across folds, a confusion matrix, an analysis of typical errors and a limitations statement.

## Why it matters
Two teams build a model for the same task. Team A reports a score of 0.82. Team B reports 0.84. Which result would you trust? Think about it for a moment. It is not possible to say yet, and the next section explains what you would need to know: how each team chose its model, how much the score moves from one run to the next, and what a trivial rule scores.

In M07-L01 you scoped a project and prepared clean data with a sealed test set. This lesson turns that into a model you can defend. The aim is not the highest number. The aim is a number you can trust and explain to someone else: the evidence for the documentation in M07-L03 and the demo in M07-L04.

## Intuition first
**Baseline first.** Before any real model, score a trivial rule on the same metric: for example, "always predict the most common class". A real model is only interesting if it beats this baseline clearly. Watch out for the metric: a rule that never predicts a rare outcome can still score a high *accuracy* (the share of correct predictions), because most cases are not rare. This is why the scope chooses a metric that looks at the rare class. In the exercises the metric is **F1 of the late class**: one number from 0 to 1 that combines *precision* (of the orders we flag as late, the share that really were late) and *recall* (of the orders that really were late, the share we flagged).

**Cross-validation: many small exams.** One validation score can be lucky. In *5-fold cross-validation* the training rows are cut into five parts (*folds*). Five times, one fold is held out to be scored (`V`) while the model is fitted on the other four (`T`):

```text
round 1:  V T T T T
round 2:  T V T T T
round 3:  T T V T T
round 4:  T T T V T
round 5:  T T T T V
```

Every row is held out once, and we get five scores. Their **mean** is our estimate, and their **spread** (the standard deviation: how far the scores typically are from the mean) tells us how much to trust the estimate. The standard deviation that NumPy computes by default divides by the number of folds; either choice is fine if you say which you used.

**Pipelines keep the folds honest.** A *Pipeline* chains preparation steps (filling missing values, scaling numbers, encoding categories) and the model into one object. Inside cross-validation, scikit-learn refits the whole pipeline on the training part of every fold. If you scale the data *before* cross-validation instead, the scaler has seen the held-out rows, and the scores come out slightly too good. That is the same leak as in M07-L01, hidden inside the folds.

**The test set is a sealed envelope.** Everything you choose (which model, which setting) is chosen with cross-validation on the training rows. The test rows are opened once, at the end, for the final score. Each time you look at the test score and then change something, a little of the test set leaks into your choices.

**Tuning.** A *hyperparameter* is a setting that you choose before fitting, such as `C` in logistic regression. `GridSearchCV` tries every value in a small list (the *grid*) with cross-validation and keeps the best one. It then refits that setting on all training rows. If the best value sits at the edge of the grid, try a wider grid.

**Reporting.** A good report has the mean and spread, a **confusion matrix** (a table that counts the test rows by true class and predicted class, so it shows *which* mistakes happen), a look at the rows that were wrong, and a list of limitations. Now we can answer the opening question. A score of 0.82 or 0.84 means little without: the baseline, the spread across folds (a gap of 0.02 can easily be inside it), how the model was chosen (was the best of many tried on the test set?), and the size of the test set. Neither team can be trusted until it says these things.

![The training rows (80 percent) are cut into five folds; in each of five rounds a different fold is held out for validation and the other four are used for fitting. The five validation scores give a mean and a spread, used to compare models and tune a setting. The test rows (20 percent) sit in a sealed box and are opened once at the end, after refitting the chosen model on all training rows.](model-selection-flow.svg)

**Text description of the diagram.** On the left, the training rows (80% of all rows) are drawn five times as a row of five boxes: round 1 to round 5. In each round a different box is dark and labelled V (held out to be scored) and the other four are light and labelled T (used for fitting). An arrow leads from these rows to a box "5 validation scores": the mean and spread for the baseline, each candidate and each value of C; choices are made here, with training rows only, and the scaler lives in the Pipeline. Below, a box with a dashed border holds the test rows (20%), marked "sealed until the very end". A second arrow says: refit the chosen model on all training rows, then open the test rows once, which gives the final score and the confusion matrix.

## Worked example
The worked example follows the whole process on scikit-learn's bundled wine data (178 wines, 3 cultivars; CC BY 4.0, checked in M07-L01). On this data several models score almost the same, which is a good place to learn how to compare them honestly. The exercises use the late-delivery orders instead. The notebook contains the same steps; the output under each block is what Python really printed.

### Step 1 -- split first and keep the test rows sealed
The scope for this example: predict the cultivar from the chemical measurements. The metric is *macro F1*, the average of the F1 scores of the three classes. The baseline is the score of always predicting the most common class. The first move is the split from M07-L01.

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split

wine = load_wine(as_frame=True)          # bundled with scikit-learn (CC BY 4.0, see M07-L01)
Xw_tr, Xw_te, yw_tr, yw_te = train_test_split(wine.data, wine.target, test_size=0.2, stratify=wine.target, random_state=6)
print("train rows:", len(Xw_tr), "| test rows:", len(Xw_te), "(the test rows stay sealed until step 6)")
```

```text
train rows: 142 | test rows: 36 (the test rows stay sealed until step 6)
```

### Step 2 -- cross-validation on the training rows
`StratifiedKFold` makes the five folds; *stratified* keeps the class shares similar in every fold, and the seed makes them repeatable. The printout shows the first 20 rows of each fold: `V` means that the row is held out in that round.

```python
from sklearn.model_selection import StratifiedKFold

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
for k, (fit_idx, val_idx) in enumerate(cv.split(Xw_tr, yw_tr), start=1):
    val = set(val_idx)
    marks = " ".join("V" if i in val else "T" for i in range(20))
    print(f"fold {k}: {marks} ... ({len(val_idx)} validation rows of {len(Xw_tr)})")
```

```text
fold 1: T V T T V T T T T T T V T T T T T T T T ... (29 validation rows of 142)
fold 2: T T T T T T T T T V V T T T T T V T V T ... (29 validation rows of 142)
fold 3: V T T T T T V V T T T T T V T T T T T T ... (28 validation rows of 142)
fold 4: T T V T T T T T T T T T T T T V T V T V ... (28 validation rows of 142)
fold 5: T T T V T V T T V T T T V T V T T T T T ... (28 validation rows of 142)
```

Every row is `V` in exactly one fold. We call the fold sizes 29, 29, 28, 28 and 28 "about equal": 142 rows cannot be cut into five equal parts.

### Step 3 -- the baseline first
A `DummyClassifier` that always predicts the most common class is the baseline.

```python
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import cross_val_score

base = cross_val_score(DummyClassifier(strategy="most_frequent"), Xw_tr, yw_tr, cv=cv, scoring="f1_macro")
print("baseline (always the most common class), macro F1 per fold:", base.round(3))
print("mean:", round(float(base.mean()), 3), "| std:", round(float(base.std()), 3))
```

```text
baseline (always the most common class), macro F1 per fold: [0.195 0.195 0.188 0.188 0.188]
mean: 0.191 | std: 0.003
```

The baseline scores about 0.19 (macro F1 averages the three classes, and it finds only one of them). Any real model must beat this clearly.

### Step 4 -- compare a few candidates inside Pipelines
We compare three candidates with the same folds and the same metric. The scaler (where a model needs one) is a step of the pipeline.

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

candidates = {
    "logistic regression": Pipeline([("scale", StandardScaler()), ("model", LogisticRegression(max_iter=1000))]),
    "random forest": Pipeline([("model", RandomForestClassifier(n_estimators=100, random_state=0))]),
    "k-nearest neighbours": Pipeline([("scale", StandardScaler()), ("model", KNeighborsClassifier())]),
}
for name, pipe in candidates.items():
    scores = cross_val_score(pipe, Xw_tr, yw_tr, cv=cv, scoring="f1_macro")
    print(f"{name:21} mean {scores.mean():.3f}  std {scores.std():.3f}  folds {scores.round(3)}")
```

```text
logistic regression   mean 0.978  std 0.018  folds [0.961 1.    1.    0.967 0.965]
random forest         mean 0.986  std 0.017  folds [1.    0.963 1.    0.967 1.   ]
k-nearest neighbours  mean 0.964  std 0.001  folds [0.963 0.963 0.965 0.967 0.965]
```

Look at the spread. Logistic regression scores 0.978 and the random forest 0.986: a gap of 0.008, while the fold scores of each model typically move by about 0.017 to 0.018. The k-nearest-neighbours model is a little lower (0.964), but its folds hardly move. With five folds and 142 rows such differences are inside the noise: another seed for the folds could change their order. A rule of thumb for this course (not a statistical test): treat a difference as real only if it is larger than the spread. Here nobody wins clearly, so we prefer the simpler model that is easier to explain: logistic regression.

### Step 5 -- what not to do: choosing by the test score
Why is the test set sealed? A small experiment. The labels below are coin flips, so no model can know them. We make 200 "models" that guess at random and score each on the same 60 test rows.

```python
rng = np.random.default_rng(0)
y_noise = rng.integers(0, 2, 60)                      # 60 test labels that are pure coin flips
scores = [(rng.integers(0, 2, 60) == y_noise).mean() for _ in range(200)]    # 200 guessers, no skill at all
print("average guesser:", round(float(np.mean(scores)), 3), "| best of 200 guessers:", round(float(max(scores)), 3))
```

```text
average guesser: 0.5 | best of 200 guessers: 0.667
```

The average guesser scores 0.5, as it should. The *best* of 200 guessers scores 0.667 and looks like a real model. If you try many options and report the one with the best test score, you report luck. That is why every choice is made with cross-validation on the training rows, and the test set is used once.

### Step 6 -- tune one setting, then test once
`C` controls how strongly logistic regression is held back from fitting the training data too closely: a small `C` means strong restraint. `GridSearchCV` tries each value of the grid with cross-validation on the training rows. The parameter name `model__C` means "the parameter `C` of the pipeline step called `model`" (step name, two underscores, parameter name).

```python
from sklearn.model_selection import GridSearchCV

grid = GridSearchCV(candidates["logistic regression"], {"model__C": [0.001, 0.01, 0.1, 1, 10]}, cv=cv, scoring="f1_macro")
grid.fit(Xw_tr, yw_tr)                                # uses the training rows only
table = pd.DataFrame(grid.cv_results_)[["param_model__C", "mean_test_score", "std_test_score"]]
print(table.round(3).to_string(index=False))
print("best C:", grid.best_params_["model__C"])
```

```text
 param_model__C  mean_test_score  std_test_score
          0.001            0.592           0.111
          0.010            0.993           0.013
          0.100            0.986           0.017
          1.000            0.978           0.018
         10.000            0.972           0.042
best C: 0.01
```

The best value is `C = 0.01`, with a mean of 0.993. It is not at the edge of the grid, so the grid is wide enough. Only now do we look at the test rows, once:

```python
from sklearn.metrics import confusion_matrix, f1_score

best = grid.best_estimator_                           # already refitted on all training rows
pred = best.predict(Xw_te)                            # the one and only look at the test rows
print("test macro F1:", round(float(f1_score(yw_te, pred, average="macro")), 3), "on", len(yw_te), "rows")
names = ["class_0", "class_1", "class_2"]
matrix = pd.DataFrame(confusion_matrix(yw_te, pred), index=["true " + n for n in names], columns=["pred " + n for n in names])
print(matrix)
```

```text
test macro F1: 0.945 on 36 rows
              pred class_0  pred class_1  pred class_2
true class_0            12             0             0
true class_1             1            12             1
true class_2             0             0            10
```

Rows of the confusion matrix are the true classes, columns the predicted classes. The diagonal holds the correct predictions. Every other cell is one particular kind of mistake: here, one wine of class_1 was taken for class_0 and one for class_2. The cells add up to the 36 test rows.

### Step 7 -- look at the errors and write the limitations
A single score does not say which mistakes happen. Look at the rows that were wrong and compare them with typical rows of the classes.

```python
wrong = Xw_te[pred != yw_te]
print(pd.DataFrame({"true": yw_te[pred != yw_te], "predicted": pred[pred != yw_te]}))
print(wrong[["alcohol", "flavanoids", "color_intensity"]].round(2))
print("class means of the same columns (train rows):")
print(Xw_tr.groupby(yw_tr)[["alcohol", "flavanoids", "color_intensity"]].mean().round(2))
```

```text
    true  predicted
83     1          2
95     1          0
    alcohol  flavanoids  color_intensity
83    13.05        1.59              4.8
95    12.47        2.27              2.6
class means of the same columns (train rows):
        alcohol  flavanoids  color_intensity
target                                      
0         13.73        2.99             5.52
1         12.23        2.03             3.04
2         13.15        0.79             7.41
```

A results summary, written the honest way:

- **Result:** cross-validation on the training rows gave a macro F1 of 0.993 +/- 0.013 for the tuned logistic regression (5 folds). That number is slightly optimistic, because this setting was picked for having the best cross-validation score. The sealed test rows gave 0.945 on 36 rows, with 2 mistakes: that is the number to quote, together with its small size.
- **Errors:** both mistakes are wines of class_1, the class in the middle. Wine 83 lies between class_1 and class_2 in the three printed columns (its alcohol is close to the class_2 average). Wine 95 looks like a typical class_1 wine in these three columns, so one of the other ten measurements must have misled the model. Looking at errors does not always explain them, and that is worth writing down too.
- **Limitations:** 178 wines from one region; a test set of 36 rows, so one more mistake changes the score by about 3 points; no check on wines from elsewhere. The result says nothing about other kinds of wine.

## Exercises
Do these in the notebook (option 3 above). Each one has an automatic check. For each exercise, replace every `...` with your answer, run your cell, then run the check cell below it. If the check fails, read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer and run both cells again. If you see `NameError`, run the earlier cells first. When your answer is right, the check prints `Correct!`.

The exercises use the late-delivery orders from M07-L01. A setup cell in the notebook regenerates them with the same generator, removes the duplicate rows and the leakage column, and makes the 80/20 split with seed 42. It also defines the folds `cv`, the metric `F1` (the F1 score of the late class), and a helper `make_preprocess` that fills missing values, optionally scales the numbers and one-hot encodes the carrier. About 1 order in 5 is late.

### Warm-up
**The baseline score.** Score the baseline `dummy` (it always predicts the most common class, "on time") with the 5 folds `cv` on the **training** rows. Store the mean of the five fold scores in `baseline_acc` (scoring `"accuracy"`) and in `baseline_f1` (scoring `F1`). When you have both numbers, compare them: which of the two would make a useless model look good?

### Practice
**Practice 1 -- compare two models with cross-validation.** Build one `Pipeline` for each model, with the steps `"prep"` (from `make_preprocess`) and `"model"`: the logistic regression `LogisticRegression(max_iter=1000, class_weight="balanced")` with `make_preprocess(True)`, and the random forest `RandomForestClassifier(n_estimators=100, min_samples_leaf=5, class_weight="balanced", random_state=42)` with `make_preprocess(False)`. (`class_weight="balanced"` makes the rare late orders count more while fitting.) Score each with `cross_val_score` on the training rows, with `cv` and `scoring=F1`, and fill `results` with a tuple `(mean, std)` of the five fold scores for each model name, using the array's `.mean()` and `.std()`.

**Practice 2 -- is one model clearly better?** Write `verdict(scores_a, scores_b)` for two lists of fold scores. Let `diff` be the mean of the first list minus the mean of the second, and `spread` the larger of the two standard deviations. Return `"A"` if `diff` is greater than `spread`, `"B"` if `-diff` is greater than `spread`, and `"no clear difference"` otherwise.

### Challenge
**Tune on the training data, test once.** Write `select_and_test(X_train, y_train, X_test, y_test)`. It builds a pipeline (`make_preprocess(True)` and `LogisticRegression(max_iter=1000, class_weight="balanced")`), tunes `C` over the grid `[0.01, 0.1, 1, 10]` with `GridSearchCV` (`cv=cv`, `scoring=F1`; the parameter is called `model__C`) on the **training** rows only, predicts the test rows **once** with the refitted best pipeline, and returns a dictionary with the best `C`, the best cross-validation F1, the test F1 and the confusion matrix. The check runs your function on this split, on another split and with the test labels flipped. Why the last test? The tuning must not be able to see the test labels, so flipping them must change nothing about the chosen `C` or the cross-validation score.

## Common mistakes

### Choosing the model with the best test score
**What happens:** the reported score is higher than what the model does on new data. **Why:** every time you pick something because of the test score, the test set helps to make the choice, and it is no longer unseen (the 200 guessers in the worked example show this). **Fix:** choose with cross-validation on the training rows, and look at the test set once.

### Treating a small difference as proof
**What happens:** "0.84 beats 0.83, so we use model B". **Why:** the fold scores of one model typically move by more than that, and another seed could reverse the order. **Fix:** report the mean and the spread, and call a difference real only if it is larger than the spread. If models tie, prefer the simpler one.

### Believing that a more complex model is always better
**What happens:** a random forest or a neural network is used for a task where a simple model scores the same. **Why:** on small tabular data, the baseline and simple models often come close, and they are faster, easier to explain and easier to maintain. **Fix:** always include a simple model in the comparison, and ask what the extra complexity buys.

### Scaling the data outside the Pipeline
**What happens:** you scale all training rows, then run cross-validation. The scores look a little better than they should. **Why:** the scaler learned its mean and spread from rows that cross-validation later holds out. **Fix:** put the scaler, imputers and encoders inside the Pipeline, so that they are refitted in every fold.

### Trusting one metric
**What happens:** "accuracy 0.85" sounds fine for a model that misses most of the late orders. **Why:** one number hides which mistakes happen. **Fix:** use the metric from the scope, and read the confusion matrix. Look at the rows that were wrong.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Why do we use the test set only once, at the very end?

- **A.** It is too large to use more than once
- **B.** Every time we choose something because of the test score, the test set stops being unseen, so the final number becomes too optimistic
- **C.** Cross-validation already uses it
- **D.** scikit-learn forbids a second prediction on the same rows

<details><summary>Show answer</summary>

**Answer:** B. Every time we choose something because of the test score, the test set stops being unseen, so the final number becomes too optimistic

The test set is a sealed envelope that stands in for future data. If you pick a model or a setting by its test score, the choice has already been shaped by those rows, and the score you report no longer says how the model does on data it has not influenced. Do all choosing with cross-validation on the training data, then test once.

</details>

**Question 2.** In 5-fold cross-validation, model A scores 0.81 +/- 0.03 and model B scores 0.82 +/- 0.04 (mean +/- spread across folds). What is the fair conclusion?

- **A.** B is clearly better, because 0.82 is higher than 0.81
- **B.** A is clearly better, because its spread is smaller
- **C.** We cannot tell them apart: the difference of 0.01 is smaller than the spread across folds, so prefer the simpler or cheaper model
- **D.** Both models are bad, because neither reaches 0.90

<details><summary>Show answer</summary>

**Answer:** C. We cannot tell them apart: the difference of 0.01 is smaller than the spread across folds, so prefer the simpler or cheaper model

The scores move by 0.03 to 0.04 from fold to fold, so a gap of 0.01 is well inside that noise. With a different split the order could easily flip. When models tie, a simpler model that is easier to explain is usually the better choice. Whether 0.81 is good enough depends on the baseline and the scope, not on 0.90.

</details>

**Question 3.** Where must a scaler go so that cross-validation does not leak information between folds?

- **A.** Fitted on all the data before cross-validation starts
- **B.** Fitted on the test set, then applied to the training set
- **C.** Inside the Pipeline, so that it is fitted again on the training part of every fold
- **D.** It does not matter: scaling never changes a score

<details><summary>Show answer</summary>

**Answer:** C. Inside the Pipeline, so that it is fitted again on the training part of every fold

A scaler fitted on all rows has already seen the rows that cross-validation holds out, so the held-out scores come out slightly too good. Putting the scaler (and any imputer or encoder) in a Pipeline makes scikit-learn refit it on the training part of each fold only.

</details>

**Question 4.** A model predicts 200 test orders. What does this code print?

```python
from sklearn.metrics import confusion_matrix

y_true = [1] * 30 + [0] * 170
y_pred = [1] * 20 + [0] * 10 + [1] * 5 + [0] * 165
print(confusion_matrix(y_true, y_pred).sum())
```

<details><summary>Show answer</summary>

**Answer:** `200`

A confusion matrix counts every test row exactly once, in the cell for its true class and its predicted class, so the cells add up to the number of test rows: 200. Here it is [[165, 5], [10, 20]]: 5 on-time orders were wrongly flagged and 10 late orders were missed.

</details>

**Question 5.** Which sentence is an honest limitation for a late-delivery model that was trained and tested on invented orders?

- **A.** The model is accurate, so it will work in every shop
- **B.** It was trained and tested on invented orders from one generator and tested on only 200 orders, so real shops may differ and the score could move by several points
- **C.** Cross-validation was used, so there are no limitations
- **D.** Limitations only matter for beginner projects

<details><summary>Show answer</summary>

**Answer:** B. It was trained and tested on invented orders from one generator and tested on only 200 orders, so real shops may differ and the score could move by several points

An honest limitation says what the data was, how small the test was, and what you cannot conclude. Words such as "will work everywhere" or "no limitations" cannot be supported by any test.

</details>


## Go deeper
- [scikit-learn User Guide: Cross-validation: evaluating estimator performance](https://scikit-learn.org/stable/modules/cross_validation.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause. The reference for `cross_val_score`, stratified folds and pipelines inside cross-validation. It is written as a reference, not as a lesson, so read the first sections and skip the rest at first.
- [scikit-learn User Guide: Tuning the hyper-parameters of an estimator](https://scikit-learn.org/stable/modules/grid_search.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause. Explains `GridSearchCV`, the parameter naming with double underscores and randomized search, which tries random combinations when a grid would be too large.
- [scikit-learn User Guide: Metrics and scoring: quantifying the quality of predictions](https://scikit-learn.org/stable/modules/model_evaluation.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause. Lists the available metrics (precision, recall, F1, the confusion matrix and many more) and says when each one fits. Long: use it to look things up.
