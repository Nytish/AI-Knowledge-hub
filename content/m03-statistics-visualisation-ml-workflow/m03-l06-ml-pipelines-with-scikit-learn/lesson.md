---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M03-L06"
title: "ML pipelines with scikit-learn"
module: "M03"
objectives:
  - "You will be able to describe the steps of an end-to-end ML workflow (question, data, split, preprocess, train, evaluate, final test) and map each step to code."
  - "You will be able to build a scikit-learn Pipeline that combines a ColumnTransformer (imputation, scaling for numeric columns, one-hot encoding for categorical columns) with a model, and fit and score it on training and test data."
  - "You will be able to evaluate a pipeline with cross_val_score on the training data and explain why the pipeline prevents preprocessing leakage across folds."
duration_minutes: 85
difficulty: intermediate
prerequisites: ["M03-L05"]
outcomes: ["OUT-M03-04", "OUT-M03-07"]
context_example: {region: india, description: "Predicting whether a parcel will be delivered late from distance in km, weight, destination city, courier type and order day, where some weights are missing."}
resources: ["RES-SKLEARN-COMPOSE", "RES-SKLEARN-PITFALLS", "RES-SKLEARN-CROSS-VALIDATION"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# ML pipelines with scikit-learn

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m03-statistics-visualisation-ml-workflow/m03-l06-ml-pipelines-with-scikit-learn/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 85 minutes (less if you only read). Prerequisites: M03-L05 (splits and data leakage), which builds on M03-L04 (scaling and one-hot encoding) and M02 (missing values).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces, and the diagrams are described in words. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only. This lesson needs libraries (NumPy, pandas and scikit-learn), so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account; NumPy, pandas and scikit-learn are preinstalled), or download it and run it in Jupyter on your own computer (needs Python, NumPy, pandas and scikit-learn). It runs on any CPU in under a minute and downloads nothing. All data in this lesson are invented and generated inside the notebook.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

**A note on the model.** The examples use scikit-learn's `LogisticRegression`, a model that learns to predict yes/no answers. You will learn how this model works in M04; here it is a tool. You only need three actions: `fit` (learn from training rows), `predict` (give answers for rows) and `score` (the share of answers that are right, called *accuracy*).

## Learning goals
By the end of this lesson:
1. You will be able to describe the steps of an end-to-end ML workflow (question, data, split, preprocess, train, evaluate, final test) and map each step to code.
2. You will be able to build a scikit-learn Pipeline that combines a ColumnTransformer (imputation, scaling for numeric columns, one-hot encoding for categorical columns) with a model, and fit and score it on training and test data.
3. You will be able to evaluate a pipeline with cross_val_score on the training data and explain why the pipeline prevents preprocessing leakage across folds.

## Why it matters
A courier company in India wants to warn customers when a parcel is likely to arrive late. For every parcel it knows the distance in kilometres, the weight, the destination city, the courier type (economy, standard or express) and the day of the week it was ordered. Some weights were never entered. To use this data, someone must fill the missing weights, scale the numbers, turn city and courier into numbers, train a model, and, importantly, repeat **exactly the same preparation** for every new parcel that arrives next month.

Doing this by hand works for a day. Then a second person copies the code, a third forgets one step, and the model quietly gets differently prepared data than it was trained on. In M03-L05 you saw how fitting preparation steps on all the data leaks information. A **pipeline** is scikit-learn's answer to both problems: it packs the preparation and the model into one object, so the same steps always run, in the same order, with numbers learned from the training rows only.

## Intuition first
Imagine a kitchen production line. A dish moves from station to station in a fixed order: wash, chop, cook, plate. The same line is used for every dish, whether it is a practice dish or a real order. Nobody can skip the chopping station or chop differently on Tuesdays.

A machine-learning **workflow** is also a line of stations, seven of them:

1. **Question:** what do we want to predict, and from which information?
2. **Data:** a table `X` of features (the columns we use) and a column `y` of answers.
3. **Split:** cut the rows into training rows and test rows (as in M03-L05).
4. **Preprocess:** fill missing values, scale numbers, encode categories. The numbers needed for this (medians, means, spreads, lists of categories) are learned from the training rows only.
5. **Train:** let the model learn from the prepared training rows.
6. **Evaluate:** estimate how good the model is, using the training rows only, while you are still making choices (this lesson uses *cross-validation*).
7. **Final test:** score the model on the test rows, once.

In M03-L05 a separate validation set did the job of step 6. Cross-validation does the same job with the training rows alone, so here we only split into training and test rows.

![Seven numbered boxes in two rows: question, data, split, preprocess, train, evaluate, final test. Boxes preprocess and train are grey; the final test box is cross-hatched.](workflow.svg)

**Text description of the diagram.** Seven numbered boxes joined by arrows, in two rows. Row one, left to right: 1 Question, 2 Data, 3 Split, 4 Preprocess. An arrow leads from box 4 down to row two, which reads left to right: 5 Train, 6 Evaluate, 7 Final test. Boxes 4 and 5 are light grey: together they live in one Pipeline object. Box 7 is cross-hatched: the test rows are used once, at the very end. Boxes are told apart by shade, pattern and words.

Steps 4 and 5 are where hand-made code goes wrong, so scikit-learn lets you chain them. Two objects do the chaining:

- A **ColumnTransformer** applies different preparation to different groups of columns: one recipe for the number columns, another for the text columns.
- A **Pipeline** runs a list of named steps in order: the ColumnTransformer first, then the model.

![A raw table enters a ColumnTransformer with a num branch (SimpleImputer, StandardScaler) and a cat branch (OneHotEncoder); the branches join and enter LogisticRegression; a dashed frame labelled Pipeline surrounds both.](pipeline.svg)

**Text description of the diagram.** From left to right: a raw table goes into a ColumnTransformer. Inside it the table splits into two branches. The upper branch, "num", handles the number columns with two steps: SimpleImputer (fill missing values) then StandardScaler. The lower branch, "cat", handles the text columns with one step: OneHotEncoder. The two branches join into one wide table of numbers that goes into LogisticRegression, the model, which gives the predictions. A dashed frame around the transformer and the model is labelled "Pipeline".

## Worked example
The notebook contains the same steps. The output under each block is what the code really printed. To keep the exercises fresh, the worked example uses a different table from the exercises: `bikes`, 800 invented bike-share trips with `start_hour`, `temperature_c` (6 percent missing), `weather` (clear, cloudy or rain), `member_type` (member or casual) and the answer `long_trip` (1 if the trip lasted more than 30 minutes). The exercises use invented parcel data.

### Step 1 -- what goes wrong with hand-made preprocessing
We prepare the bike training rows by hand (fill missing temperatures with the median, one-hot encode with pandas) and train a model on the result. Then someone passes the raw test table and forgets to repeat the preparation.

```python
bike_features = ["start_hour", "temperature_c", "weather", "member_type"]
bike_train, bike_test, bike_y_train, bike_y_test = train_test_split(
    bikes[bike_features], bikes["long_trip"], test_size=0.2, random_state=0, stratify=bikes["long_trip"])

fill = bike_train["temperature_c"].median()
train_ready = pd.get_dummies(bike_train.fillna({"temperature_c": fill}), columns=["weather", "member_type"], dtype=float)
by_hand = LogisticRegression(max_iter=1000).fit(train_ready, bike_y_train)

try:
    by_hand.predict(bike_test)
except Exception as exc:
    print(type(exc).__name__ + ":", str(exc).splitlines()[0])
```

```text
ValueError: The feature names should match those that were passed during fit.
```

The model learned from a table with columns such as `weather_rain`; the raw table has a column called `weather`. Here scikit-learn catches the mismatch. A quieter version is worse: a step repeated with a slightly different number, which gives wrong answers without any error. A **Pipeline** stores the preparation steps together with the model, so the same steps run on every table.

### Step 2 -- build one pipeline
The code below is the whole recipe. Read it as the picture above: a `ColumnTransformer` with two branches, followed by the model.

```python
bike_numeric = ["start_hour", "temperature_c"]
bike_categorical = ["weather", "member_type"]

numeric_steps = Pipeline([("impute", SimpleImputer(strategy="median")),
                          ("scale", StandardScaler())])
bike_preprocess = ColumnTransformer([("num", numeric_steps, bike_numeric),
                                     ("cat", OneHotEncoder(handle_unknown="ignore"), bike_categorical)])
bike_model = Pipeline([("preprocess", bike_preprocess),
                       ("clf", LogisticRegression(max_iter=1000))])

bike_model.fit(bike_train, bike_y_train)          # learns the numbers AND the model, on training rows only
print("steps:", list(bike_model.named_steps))
print("training accuracy:", round(bike_model.score(bike_train, bike_y_train), 3))
print("predictions for the first 5 test trips:", bike_model.predict(bike_test.head(5)))
```

```text
steps: ['preprocess', 'clf']
training accuracy: 0.791
predictions for the first 5 test trips: [0 0 1 0 0]
```

The training accuracy is optimistic, because the model has seen these rows (M03-L05); Step 4 gives an honest estimate.

What each part does:

- `SimpleImputer(strategy="median")` fills each missing value with the median of its column, a middle value that outliers hardly move. The median is learned from the training rows.
- `StandardScaler()` shifts and scales each number column to a mean of 0 and a spread of 1, as in M03-L04.
- `OneHotEncoder(handle_unknown="ignore")` turns each text category into its own 0/1 column. The categories it knows are those seen in the training rows.
- `ColumnTransformer` takes `(name, transformer, columns)` triples. The name is a label you choose. The first branch is itself a small `Pipeline`, because the number columns need two steps.
- `Pipeline` takes `(name, step)` pairs. `fit` fits each step in order on the training rows; `predict` and `score` push any table through the same steps. `named_steps` lists the step names.

The pipeline can also be printed as text, one branch per line:

```python
for name, branch, columns in bike_model.named_steps["preprocess"].transformers:
    print(f"branch '{name}': {type(branch).__name__} on {columns}")
print("columns going into the model:", bike_model.named_steps["preprocess"].get_feature_names_out().shape[0])
```

```text
branch 'num': Pipeline on ['start_hour', 'temperature_c']
branch 'cat': OneHotEncoder on ['weather', 'member_type']
columns going into the model: 7
```

Two number columns plus three weather columns plus two member-type columns make seven columns for the model.

### Step 3 -- a category the model has never seen
Real data brings surprises. Suppose a test trip has the weather type `fog`, which the training rows never had.

```python
new_trip = bike_test.head(1).assign(weather="fog")        # a weather type never seen in training

strict = OneHotEncoder().fit(bike_train[["weather"]])
try:
    strict.transform(new_trip[["weather"]])
except ValueError as exc:
    print("default encoder   ->", str(exc).splitlines()[0])

print("pipeline (ignore) ->", bike_model.predict(new_trip))
```

```text
default encoder   -> Found unknown categories ['fog'] in column 0 during transform
pipeline (ignore) -> [0]
```

By default `OneHotEncoder` stops with an error. With `handle_unknown="ignore"` the unknown category becomes a row of zeros and the model still answers. That is why the pipeline above sets it.

### Step 4 -- cross-validation: an honest estimate without the test set
While you choose between models, the test rows must stay locked away. **Cross-validation** estimates the score from the training rows alone. Cut the training rows into k parts called *folds*. Learn from k-1 folds, check on the remaining one, and repeat so that every fold is the checking fold once. For 10 rows and 5 folds:

```python
rows = np.arange(10)
for k, (fit_idx, check_idx) in enumerate(KFold(n_splits=5).split(rows), start=1):
    print(f"fold {k}: learn from rows {fit_idx.tolist()}  |  check on rows {check_idx.tolist()}")
```

```text
fold 1: learn from rows [2, 3, 4, 5, 6, 7, 8, 9]  |  check on rows [0, 1]
fold 2: learn from rows [0, 1, 4, 5, 6, 7, 8, 9]  |  check on rows [2, 3]
fold 3: learn from rows [0, 1, 2, 3, 6, 7, 8, 9]  |  check on rows [4, 5]
fold 4: learn from rows [0, 1, 2, 3, 4, 5, 8, 9]  |  check on rows [6, 7]
fold 5: learn from rows [0, 1, 2, 3, 4, 5, 6, 7]  |  check on rows [8, 9]
```

Every row is checked exactly once, and never in a fold that learned from it. `cross_val_score` does all of this in one call. For a model that answers yes/no it keeps the share of each answer similar in every fold (the idea of `stratify` from M03-L05).

```python
scores = cross_val_score(bike_model, bike_train, bike_y_train, cv=5)
print("five fold scores:", scores.round(3))
print(f"mean {scores.mean():.3f}, spread (std) {scores.std():.3f}")
```

```text
five fold scores: [0.781 0.828 0.758 0.75  0.773]
mean 0.778, spread (std) 0.027
```

A single score would hide how much the result moves. The five scores run from 0.75 to 0.828; their mean is 0.778 and their spread (the standard deviation, from M03-L01) is 0.027. Report both: "about 0.78, give or take 0.03".

### Step 5 -- why the whole pipeline goes into cross_val_score
Look at the two versions below. In the first, the imputer and scaler are fitted on all training rows, *then* cross-validation starts. In the second, the whole pipeline is given to `cross_val_score`, so in each fold the imputer, scaler and encoder learn from that fold's learning rows only.

```python
ready = pd.get_dummies(bike_train, columns=["weather", "member_type"], dtype=float)
ready[bike_numeric] = SimpleImputer(strategy="median").fit_transform(ready[bike_numeric])
ready[bike_numeric] = StandardScaler().fit_transform(ready[bike_numeric])
leaky = cross_val_score(LogisticRegression(max_iter=1000), ready, bike_y_train, cv=5)

safe = cross_val_score(bike_model, bike_train, bike_y_train, cv=5)
print(f"leaky: mean {leaky.mean():.3f}, std {leaky.std():.3f}")
print(f"safe : mean {safe.mean():.3f}, std {safe.std():.3f}")
```

```text
leaky: mean 0.778, std 0.027
safe : mean 0.778, std 0.027
```

The two outputs are the same here. That is honest and expected: scaling and median filling are mild steps, and the data are simple. The leaky way still breaks the rule that the checking rows of a fold must not influence any learned number. With steps that learn more (choosing columns, tuning settings, or models that memorise) the leak can change the score a lot. A pipeline makes the safe version the *easy* version, so you never have to wonder.

### Step 6 -- the final test, once
Only when you have chosen your pipeline do you fit it on the training rows and score it on the test rows, one time.

```python
bike_model.fit(bike_train, bike_y_train)
print("always guessing 'short trip' scores :", round(1 - bike_y_test.mean(), 3))
print("final test accuracy (used once)     :", round(bike_model.score(bike_test, bike_y_test), 3))
```

```text
always guessing 'short trip' scores : 0.694
final test accuracy (used once)     : 0.8
```

The pipeline beats the "always guess short" baseline of 0.694. If you now go back and change the model because of this number, the test set has become a validation set. The next steps beyond this lesson, such as searching for the best settings with `GridSearchCV`, also run inside cross-validation on the training rows; you will meet them later in the course.

## Exercises
Do these in the notebook (option 3 above): the in-browser runner is not available for this lesson. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:` and tells you what to look at. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: run the cells above first, including the setup cell and the earlier exercises. When your answer is right, the check prints `Correct!`.

### Warm-up
**Put the workflow in order.** The notebook prints seven snippets of a parcel workflow, labelled A to G in scrambled order. Build `workflow`: a list of seven pairs `(step_name, snippet_letter)`, in this order of step names: `question`, `data`, `split`, `preprocess`, `train`, `evaluate`, `final test`. Each pair gives the letter of the snippet that belongs to that step. The check tells you which step has the wrong snippet.

### Practice
**Build, fit and score a pipeline.** The setup cell gives you the parcel columns (`NUMERIC` and `CATEGORICAL`, with missing weights) and a split into 1 200 training rows and 300 test rows. Build `preprocess`, a `ColumnTransformer` with a `"num"` branch (median imputation, then `StandardScaler`) and a `"cat"` branch (`OneHotEncoder` that ignores unknown categories). Build `model`, a `Pipeline` with the steps `"preprocess"` and `"clf"` (`LogisticRegression(max_iter=1000)`). Fit it on the training rows and store the accuracy on the test rows as `test_accuracy`. The check inspects the types, names and settings, tries a city the model has never seen, and compares your accuracy with the reference to three decimals.

### Challenge
**Cross-validate and repair a leaky snippet.** The starter shows a leaky way to cross-validate the parcel data: the imputer and the scaler are fitted on all training rows first. Build `safe_model`, a pipeline whose first step is a `ColumnTransformer` that does all the preprocessing (the same as in the practice; you may reuse `preprocess`) and whose last step is the model. Cross-validate it with five folds on the raw `X_train` and `y_train`, and store the fold scores as `scores`, their mean as `cv_mean` and their standard deviation as `cv_std` (use `scores.std()`). Then build `small_model`, the same pipeline without the `weekday` column, store its five-fold cross-validation mean as `small_mean`, and set `best_model` to `"all columns"` or `"no weekday"`, whichever has the higher cross-validation mean. Choose with cross-validation on the training rows only: the test rows stay locked away. The check recomputes your scores and builds its own reference pipelines, so typing numbers will not work.

## Common mistakes

### Preparing the training data by hand and forgetting the same steps for new data
**What happens:** the model was trained on a prepared table, and new rows go in raw or with slightly different steps; you get an error or, worse, quiet wrong answers (Step 1). **Why:** preparation lives in code that is easy to copy wrongly. **Fix:** put the preparation and the model into one `Pipeline`, and call `predict` on raw rows.

### Scaling the whole training set before cross-validation
**What happens:** the data are scaled, then given to `cross_val_score`. **Why it is wrong:** every fold's checking rows have already helped to decide the means and spreads, so the estimate is not fully honest (Step 5; the effect is small for scaling and larger for steps that learn more). **Fix:** pass the whole pipeline and the raw training rows to `cross_val_score`.

### Fitting on the test set, or tuning with it
**What happens:** `pipeline.fit(X_test, y_test)`, or trying three pipelines and keeping the one with the best test score. **Why it is wrong:** the test rows should only be scored, once, at the end; fitting on them or choosing with them destroys the honest final number. **Fix:** fit on training rows, compare options with cross-validation or a validation set, and score the test rows once.

### Expecting OneHotEncoder to cope with a new category by default
**What happens:** a category such as `fog` appears in new data and `transform` stops with `Found unknown categories` (Step 3). **Why:** the encoder only knows the categories it saw in `fit`. **Fix:** write `OneHotEncoder(handle_unknown="ignore")`, then check that an all-zero row for a new category is acceptable for your problem.

### Reading one cross-validation score as exact
**What happens:** "the model scores 0.778" is reported as if it were a precise number. **Why it is wrong:** the five fold scores in Step 4 run from 0.75 to 0.828; a different cut into folds would give a slightly different mean. **Fix:** report the mean and the spread, for example "0.78 plus or minus 0.03".

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Which order of the workflow steps is correct?

- **A.** split, preprocess, define the question, train, final test, evaluate
- **B.** define the question, get the data, split, preprocess, train, evaluate, final test
- **C.** get the data, train, preprocess, split, final test, evaluate
- **D.** define the question, preprocess, split, get the data, evaluate, train, final test

<details><summary>Show answer</summary>

**Answer:** B. define the question, get the data, split, preprocess, train, evaluate, final test

You first say what you want to predict, then collect the data, then split it so that a test part stays locked away. Preprocessing and training use the training part only. You evaluate while you are still choosing, and the final test comes last, once.

</details>

**Question 2.** Some columns of a table are numbers and some are text categories. Which scikit-learn object applies different preprocessing to different groups of columns?

- **A.** Pipeline
- **B.** ColumnTransformer
- **C.** cross_val_score
- **D.** train_test_split

<details><summary>Show answer</summary>

**Answer:** B. ColumnTransformer

A ColumnTransformer takes (name, transformer, columns) triples and applies each transformer to its own columns. A Pipeline chains steps one after another, cross_val_score measures a score, and train_test_split cuts a table into parts.

</details>

**Question 3.** What does this code print?

```python
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

pipe = Pipeline([("scale", StandardScaler()), ("clf", LogisticRegression())])
print(list(pipe.named_steps))
```

<details><summary>Show answer</summary>

**Answer:** `['scale', 'clf']`

named_steps is a dictionary-like object whose keys are the step names you chose, in the order of the steps. list() turns the keys into a list.

</details>

**Question 4.** Why should you pass the whole pipeline to cross_val_score instead of scaling the data first and passing the scaled data?

- **A.** Because pipelines make the model more accurate
- **B.** Because then each fold learns its scaling numbers from its own training part only, so the checking part stays unseen
- **C.** Because cross_val_score cannot accept plain arrays
- **D.** Because it makes the cross-validation run in a single fold

<details><summary>Show answer</summary>

**Answer:** B. Because then each fold learns its scaling numbers from its own training part only, so the checking part stays unseen

If you scale first, the scaler has already looked at every row, including the rows that each fold will use for checking. A pipeline repeats the fitting inside every fold on that fold's training part only. It does not make the model more accurate; it makes the score honest.

</details>

**Question 5.** Five-fold cross-validation gives the scores 0.81, 0.79, 0.83, 0.80 and 0.82. Which summary is fair?

- **A.** Exactly 0.83, because that is the best fold
- **B.** About 0.81, and single folds differ from it by about 0.01 to 0.02
- **C.** 0.79, the worst fold, because it is the safest number
- **D.** The score is unknown because the folds disagree

<details><summary>Show answer</summary>

**Answer:** B. About 0.81, and single folds differ from it by about 0.01 to 0.02

The mean of the five scores is 0.81, and their spread (standard deviation, as `scores.std()` on a NumPy array computes it) is about 0.014. (pandas' `.std()` would give 0.016.) Reporting the mean together with the spread shows both the typical score and how stable it is. Picking the best or the worst fold hides that.

</details>

## Go deeper
- [scikit-learn User Guide: Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence, and we only link to it. The reference for `Pipeline` and `ColumnTransformer`, with more ways to build them (such as `make_pipeline`). Read the first sections on `Pipeline` and `ColumnTransformer`; the later ones go far beyond this lesson.
- [scikit-learn User Guide: Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html) -- scikit-learn developers; free public documentation under the BSD-3-Clause licence. Explains data leakage during preprocessing and shows why a pipeline is the fix, which is Step 5 of this lesson with more examples.
- [scikit-learn User Guide: Cross-validation: evaluating estimator performance](https://scikit-learn.org/stable/modules/cross_validation.html) -- scikit-learn developers; free public documentation under the BSD-3-Clause licence. Covers `cross_val_score`, other ways to cut folds and how to read the results. It is long and technical; read the opening sections up to the first examples.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
