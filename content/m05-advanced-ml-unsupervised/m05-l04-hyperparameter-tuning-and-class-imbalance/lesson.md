---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M05-L04"
title: "Hyperparameter tuning and class imbalance"
module: "M05"
objectives:
  - "You will be able to tune hyperparameters with GridSearchCV or RandomizedSearchCV over a whole Pipeline, so that preprocessing is refit inside each fold and the test set stays untouched."
  - "You will be able to handle an imbalanced target with stratified splits, class_weight='balanced' and a suitable metric (recall, F1 or average precision) instead of accuracy."
  - "You will be able to report a final model honestly by evaluating it once on the held-out test set and explaining why the best cross-validation score is optimistic."
duration_minutes: 90
difficulty: "advanced"
prerequisites: ["M05-L03"]
outcomes: ["OUT-M05-03", "OUT-M05-07"]
context_example: {"region": "india", "description": "Detecting the roughly 5% of loan applicants who will default (synthetic, imbalanced), where the business cares most about catching defaulters."}
resources: ["RES-SKLEARN-GRID-SEARCH", "RES-SKLEARN-MODEL-EVALUATION"]
notebook: "notebook.ipynb"
gpu: "none"
license_content: "CC-BY-SA-4.0"
license_code: "MIT"
---


# Hyperparameter tuning and class imbalance

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m05-advanced-ml-unsupervised/m05-l04-hyperparameter-tuning-and-class-imbalance/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 90 minutes (less if you only read). Prerequisites: M05-L03 (gradient boosting).*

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
1. You will be able to tune hyperparameters with GridSearchCV or RandomizedSearchCV over a whole Pipeline, so that preprocessing is refit inside each fold and the test set stays untouched.
2. You will be able to handle an imbalanced target with stratified splits, class_weight='balanced' and a suitable metric (recall, F1 or average precision) instead of accuracy.
3. You will be able to report a final model honestly by evaluating it once on the held-out test set and explaining why the best cross-validation score is optimistic.

## Why it matters
Suppose a lender in India expects about 5% of loan applicants to default, and the business cares most about catching those applicants. (The borrowers in this lesson are synthetic.) A model that approves everybody is right 95% of the time and catches **zero** defaulters. If you tune such a model for accuracy, the search happily prefers the models that ignore the rare group.

Two skills fix this. **Tuning** finds good settings (hyperparameters) in a disciplined way without peeking at the test set. **Handling imbalance** means choosing metrics, class weights and splits that respect the rare class. The same pattern appears in fraud screening, rare diseases and fault detection.

## Intuition first
A **hyperparameter** is a setting you choose *before* training, such as the number of neighbours or the strength of regularisation, as opposed to a **parameter** the model learns from the data. Finding good hyperparameters is a search problem, and a search needs a fair judge. The judge is cross-validation from M05-L01:

- **Grid search** tries every combination from lists you give. A grid of 3 values for one setting and 4 for another is 12 candidates; with 5 folds each candidate is fitted 5 times.
- **Random search** tries a fixed number of random combinations. It is cheaper when there are many settings.

For each candidate the search computes the mean cross-validation score and keeps the best. Then it **refits** that best setting on all the training rows. Finally *you* look at the test set once.

![Nested boxes: all rows are split into a locked test set and training rows. Inside the training rows, five folds are used for each candidate setting. The best setting is refitted on all training rows and scored once on the test set.](tuning.svg)

**Text description of the diagram.** The whole dataset is cut into two parts: a locked "test set" on the right and "training rows" on the left. Inside the training rows, an arrow labelled "cross-validation: 5 folds per candidate" leads to a table of candidate settings with their scores. An arrow from the best candidate leads to "refit on all training rows", and a last arrow leads to "score once on the test set".

Why must the scaler live inside the searched pipeline? A scaler learns the mean and spread of the rows it sees. Inside the pipeline it is refitted on the fitting rows of every fold, so the validation rows never influence it (the leakage rule from M05-L01).

**Imbalance.** When one class is rare, three things change.

1. **Accuracy misleads.** Always answering "common class" scores high. Use **recall** (share of the rare class you catch), **precision** (share of your alarms that are right), **F1** (a single number combining the two), or **average precision** (summarises the precision-recall trade-off over all thresholds).
2. **Splits must be stratified** so each fold keeps the same share of rare rows. `StratifiedKFold` and `stratify=y` do that.
3. **Class weights** make mistakes on the rare class cost more: `class_weight="balanced"`. This usually catches more of the rare class (higher recall) at the price of more false alarms (lower precision). It is a trade, not a free gain.

Finally, the best cross-validation score is **optimistic**. You picked the maximum of many noisy estimates, so some of its height is luck. The honest number comes from the test set, evaluated once.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. Every output is what the code really printed (library versions can change the last digits).

### Step 1 -- a search over a whole pipeline
We start with the bundled breast-cancer table (a teaching dataset, not medical advice), where both classes are common. First lock away a test set. The model is a **pipeline**: scale the columns, then k-nearest-neighbours (a model that predicts from the closest training rows). Its settings (hyperparameters) are the number of neighbours and how neighbours are weighted.

```python
X_bc, y_bc = load_breast_cancer(return_X_y=True)
Xb_train, Xb_test, yb_train, yb_test = train_test_split(X_bc, y_bc, test_size=0.25, random_state=0, stratify=y_bc)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)

knn_pipe = Pipeline([("scale", StandardScaler()), ("knn", KNeighborsClassifier())])
grid = {"knn__n_neighbors": [1, 3, 5, 9, 15], "knn__weights": ["uniform", "distance"]}
print("candidate settings:", len(ParameterGrid(grid)), "| folds:", cv.get_n_splits(),
      "| model fits:", len(ParameterGrid(grid)) * cv.get_n_splits(), "(plus one final refit)")
```

```text
candidate settings: 10 | folds: 5 | model fits: 50 (plus one final refit)
```


```python
search = GridSearchCV(knn_pipe, grid, cv=cv, scoring="accuracy").fit(Xb_train, yb_train)
table = pd.DataFrame(search.cv_results_)[["param_knn__n_neighbors", "param_knn__weights", "mean_test_score", "std_test_score", "rank_test_score"]]
print(table.sort_values("rank_test_score").head(5).round(4).to_string(index=False))
print("best settings:", search.best_params_)
print(f"best cross-validation accuracy (best_score_): {search.best_score_:.4f}")
```

```text
 param_knn__n_neighbors param_knn__weights  mean_test_score  std_test_score  rank_test_score
                      5           distance           0.9671          0.0228                1
                      5            uniform           0.9671          0.0228                1
                      1            uniform           0.9647          0.0167                3
                      1           distance           0.9647          0.0167                3
                      9            uniform           0.9647          0.0197                5
best settings: {'knn__n_neighbors': 5, 'knn__weights': 'uniform'}
best cross-validation accuracy (best_score_): 0.9671
```


```python
print(f"test accuracy of the refitted best model: {search.score(Xb_test, yb_test):.4f}")
```

```text
test accuracy of the refitted best model: 0.9510
```


Two settings tie at 0.9671; scikit-learn then reports the first one in grid order (uniform). The test accuracy is a bit different from the best cross-validation score. That is normal: both are estimates, from different rows.

### Step 2 -- random search for bigger spaces
With many settings a full grid explodes. `RandomizedSearchCV` tries a fixed number (`n_iter`) of settings drawn at random from lists or distributions. (`randint(1, 30)` from SciPy means "any whole number from 1 to 29, drawn at random".)

```python
rand = RandomizedSearchCV(knn_pipe, {"knn__n_neighbors": randint(1, 30), "knn__weights": ["uniform", "distance"]},
                          n_iter=6, cv=cv, random_state=0).fit(Xb_train, yb_train)
print("settings tried:", [(p["knn__n_neighbors"], p["knn__weights"]) for p in rand.cv_results_["params"]])
print("best:", rand.best_params_, f"| cv accuracy {rand.best_score_:.4f}")
```

```text
settings tried: [(13, 'distance'), (22, 'uniform'), (4, 'distance'), (4, 'distance'), (10, 'distance'), (22, 'uniform')]
best: {'knn__n_neighbors': 10, 'knn__weights': 'distance'} | cv accuracy 0.9741
```


Random search can draw the same setting twice (here 4/distance and 22/uniform); its best, k=10, was not in our grid, which is why its score is a little higher. Six random candidates were enough to find a score similar to the full grid. Random search is a good first move when the space is large.

### Step 3 -- the accuracy trap on imbalanced data
Now a synthetic card-fraud table: 4,000 transactions, 3% fraud. A "model" that always answers "not fraud" is the baseline.

```python
X_f, y_f = make_classification(n_samples=4000, n_features=12, n_informative=5, weights=[0.97], flip_y=0,
                               class_sep=1.5, random_state=1)
Xf_train, Xf_test, yf_train, yf_test = train_test_split(X_f, y_f, test_size=0.25, random_state=0, stratify=y_f)
print("fraud share:", y_f.mean(), "| test rows:", len(yf_test), "| frauds in test:", int(yf_test.sum()))
always_no = DummyClassifier(strategy="most_frequent").fit(Xf_train, yf_train)
print("accuracy of always answering 'not fraud':", round(always_no.score(Xf_test, yf_test), 3))
```

```text
fraud share: 0.03 | test rows: 1000 | frauds in test: 30
accuracy of always answering 'not fraud': 0.97
```


A model that never raises an alarm has a very high accuracy. Accuracy cannot tell a useful model from a useless one here.

```python
print(f"{'class_weight':<14}{'accuracy':>9}{'recall':>8}{'precision':>10}{'F1':>7}")
for cw in (None, "balanced"):
    m = make_pipeline(StandardScaler(), LogisticRegression(class_weight=cw)).fit(Xf_train, yf_train)
    p = m.predict(Xf_test)
    print(f"{str(cw):<14}{accuracy_score(yf_test, p):9.3f}{recall_score(yf_test, p):8.3f}"
          f"{precision_score(yf_test, p):10.3f}{f1_score(yf_test, p):7.3f}")
```

```text
class_weight   accuracy  recall precision     F1
None              0.973   0.233     0.636  0.341
balanced          0.848   0.933     0.157  0.269
```


Read it carefully. The plain model keeps a high accuracy but catches only a minority of the frauds. The balanced model catches many more frauds (recall up) but raises many false alarms (precision down) and its accuracy falls. Neither is "best" in general: it depends on what a missed fraud costs compared with a false alarm. The test set contains only 30 frauds, so these numbers move noticeably with the split; treat them as an illustration.

### Step 4 -- tune with a metric that fits the problem
We search the regularisation strength `C` of the balanced model, scoring each candidate by **average precision** (the area under the precision-recall curve: a single number that summarises how well the model ranks frauds above non-frauds, and does not reward predicting "not fraud" for everything).

```python
fraud_pipe = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced"))
fraud_search = GridSearchCV(fraud_pipe, {"logisticregression__C": [0.001, 0.01, 0.1, 1, 10, 100]},
                            cv=cv, scoring="average_precision").fit(Xf_train, yf_train)
print("best C:", fraud_search.best_params_["logisticregression__C"])
print(f"best_score_ (cross-validation): {fraud_search.best_score_:.3f}")
test_ap = average_precision_score(yf_test, fraud_search.predict_proba(Xf_test)[:, 1])
print(f"average precision on the test set, looked at once: {test_ap:.3f}")
```

```text
best C: 0.01
best_score_ (cross-validation): 0.278
average precision on the test set, looked at once: 0.297
```


On this one split the test number happens to be a little higher than the search score. That does not contradict the warning that follows: the test set holds only 30 frauds, so its score is noisy, and the optimism of `best_score_` shows up on average, not in every single run.

### Step 5 -- why the best score is optimistic
200 useless models that guess at random, each scored on the same 100 validation rows. We keep the one with the highest score, then score that one on 100 fresh rows.

```python
rng = np.random.default_rng(0)
truth_val = rng.integers(0, 2, 100)
guesses = rng.integers(0, 2, (200, 100))                  # 200 random "models"
val_acc = (guesses == truth_val).mean(axis=1)
best = int(np.argmax(val_acc))
truth_new = rng.integers(0, 2, 100)
print(f"best of 200 random models on the validation rows: {val_acc.max():.2f}")
print(f"the same model on 100 fresh rows: {(guesses[best] == truth_new).mean():.2f}")
```

```text
best of 200 random models on the validation rows: 0.62
the same model on 100 fresh rows: 0.46
```


The best of 200 coin-flipping models looks clearly better than chance on the data used to choose it, and falls back to about chance on new rows. A real search is milder than this (the candidates are not all useless, and there are fewer of them), but the direction is the same: **the best score from a search is slightly too good**. A larger grid makes it worse, and it also costs more time.

## Exercises
Do these in the notebook (Google Colab or local Jupyter). This lesson needs libraries (scikit-learn and others), so the in-browser Python runner is not available: use option 3. Each exercise has a **starter cell** with `...` where your answer goes, and a **check cell** right below it. Replace every `...`, run the starter cell with *Shift + Enter*, then run the check cell.

If your answer is not right yet, the check cell stops with a message such as `AssertionError: Not yet. Hint: ...`. That is normal: read the hint (the last line), change your answer, run both cells again. If you see `NameError`, a name has not been created: run the cells above it, and make sure your cell assigns the variable (for example `mean_score = ...`) instead of only printing it. When the answer is right the check prints `Correct!`.

### Warm-up
**Count the fits.** A search grid has three values for the setting `a` and four values for the setting `b`, and uses 5-fold cross-validation. Store in `n_fits` the number of model fits the search performs, **not** counting the final refit on all the training rows. Use `len` of the lists in the grid, not a typed-in answer.

### Practice
**Grid search over a pipeline on imbalanced loans.** The synthetic loan table has about 5% defaulters (`X_loan`, `y_loan`) and is already split into `Xl_train` / `Xl_test` (stratified). Run `GridSearchCV` on a pipeline of `StandardScaler()` followed by `LogisticRegression()` (use `make_pipeline`, so the step name is `logisticregression`). Search `C` in `[0.01, 0.1, 1, 10]` with the stratified 5-fold splitter `cv_l` (given), `scoring="f1"`, fitted on the **training** rows only. Store the fitted search in `loan_search`, the best `C` in `best_C` and the best cross-validation score in `best_f1`.

### Challenge
**Weighted or not: evaluate once on the test set.** Using the same loan split, fit two pipelines (`StandardScaler()` then `LogisticRegression(C=1, class_weight=...)`) on the **training** rows: one with `class_weight=None`, one with `"balanced"`. Evaluate each **once** on the test rows. Store the recall and the F1 of the **defaulter class** (label 1) in the dictionaries `recall` and `f1` with keys `"plain"` and `"balanced"`.

Finally set `deploy` to the word `"plain"` or `"balanced"`: which model would you deploy if missing a defaulter is the costliest error? Then look at what you give up (precision) before you decide.


## Common mistakes

### Letting held-out rows influence a choice (test-set tuning, scaling or oversampling before the split)
**What happens:** the final score looks great and then drops on new data. **Why:** the test set, or the validation rows (through a scaler fitted on everything, or through copies of a rare row made before splitting), influenced the choice. This is leakage, and the fix is the same each time. **Fix:** search with a pipeline on the training rows only, do any resampling inside each training fold (this lesson uses class weights, which avoid the problem), and score the refitted winner on the test set once.

### Reporting `best_score_` as the expected score
**What happens:** you promise 0.91 and the model delivers 0.88. **Why:** `best_score_` is the maximum of many noisy estimates (Step 5), and a bigger grid costs more fits and makes the winner's luck larger. **Fix:** report the test score, and describe `best_score_` as the score the search used to choose; start with a coarse grid or a random search, then refine near the best region.

### Optimising accuracy on imbalanced data
**What happens:** the search picks a model that predicts the common class almost always. **Why:** that already scores 0.97 on the 3 % fraud table (Step 3). **Fix:** use `scoring="f1"`, `"recall"` or `"average_precision"` when the rare class matters.

### Treating `class_weight="balanced"` as free
**What happens:** recall improves but the number of false alarms explodes. **Why:** the model is pushed to predict the rare class more often (Step 3). **Fix:** look at precision and recall together, and choose using the cost of each kind of error.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of [the notebook](notebook.ipynb).

**Question 1.** How many model fits does GridSearchCV perform (not counting the final refit) for this grid with cv=4?

```python
from sklearn.model_selection import ParameterGrid
grid = {"a": [1, 2], "b": [1, 2, 3]}
print(len(ParameterGrid(grid)) * 4)
```

<details><summary>Show answer</summary>

**Answer:** `24`

The grid has 2 x 3 = 6 candidates, and each is fitted once per fold: 6 x 4 = 24 fits.

</details>

**Question 2.** Where must a StandardScaler sit when you tune a model with GridSearchCV?

- **A.** Fitted on the whole table before the search
- **B.** Inside a Pipeline that is passed to GridSearchCV
- **C.** After the search, on the test set only
- **D.** It does not matter

<details><summary>Show answer</summary>

**Answer:** B. Inside a Pipeline that is passed to GridSearchCV

Inside the pipeline, the scaler is refitted on the fitting rows of each fold, so validation rows never influence it. Scaling the whole table first leaks information from the validation rows into every fold.

</details>

**Question 3.** About 5% of your rows are positive and finding them matters. Which scoring choice suits the search best?

- **A.** accuracy
- **B.** f1 or average_precision
- **C.** the number of rows
- **D.** r2

<details><summary>Show answer</summary>

**Answer:** B. f1 or average_precision

With a rare positive class, accuracy rewards ignoring it. F1 (or recall, or average precision) looks directly at how well the rare class is found.

</details>

**Question 4.** What does class_weight='balanced' usually do to recall and precision for the rare class?

- **A.** Raises recall and lowers precision
- **B.** Lowers recall and raises precision
- **C.** Raises both
- **D.** Changes neither

<details><summary>Show answer</summary>

**Answer:** A. Raises recall and lowers precision

Mistakes on the rare class cost more, so the model predicts that class more often: more of the real cases are caught (recall up) but there are more false alarms (precision down).

</details>

**Question 5.** best_score_ from your search is 0.91 and the score on the test set is 0.88. Is something wrong?

- **A.** Yes, the test score must equal best_score_
- **B.** Not necessarily: best_score_ is the maximum of many noisy estimates, so it is expected to be a little optimistic
- **C.** Yes, you must have used the wrong metric
- **D.** Yes, the test set is too small to be used

<details><summary>Show answer</summary>

**Answer:** B. Not necessarily: best_score_ is the maximum of many noisy estimates, so it is expected to be a little optimistic

The search keeps the best of several noisy scores, so part of that score is luck. A small drop on a fresh test set is normal; report the test score as your honest estimate.

</details>

## Go deeper
- [scikit-learn User Guide 3.2: Tuning the hyper-parameters of an estimator](https://scikit-learn.org/stable/modules/grid_search.html) -- scikit-learn developers; free public documentation, BSD-3-Clause licensed code. The reference for `GridSearchCV`, `RandomizedSearchCV`, searching a pipeline, and the tips on combining search with a final test set.
- [scikit-learn User Guide 3.4: Metrics and scoring: quantifying the quality of predictions](https://scikit-learn.org/stable/modules/model_evaluation.html) -- scikit-learn developers; free. Lists every `scoring` name (`f1`, `recall`, `average_precision` and more) and explains precision, recall and the precision-recall curve.
- Data credit: the Breast Cancer Wisconsin (Diagnostic) data (scikit-learn `load_breast_cancer`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
