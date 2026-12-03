---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M07-L01"
title: "Scoping, data sourcing and preparation"
module: "M07"
objectives:
  - "You will be able to write a project scope (problem, users, target variable, success metric with a baseline, constraints, ethical risks) and check it against a scoping checklist."
  - "You will be able to choose a data source and record its origin, licence and known limitations in a short datasheet, preferring synthetic or library-bundled data."
  - "You will be able to prepare a dataset reproducibly: find missing values, duplicates and leakage columns, and split train and test sets with a fixed seed before any fitting."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M05-L04", "M05-L06"]
outcomes: ["OUT-M07-01"]
context_example: {region: global, description: "A small online shop wants to predict which orders will arrive late so it can warn customers early (seeded synthetic order data)."}
resources: ["RES-SKLEARN-TOY-DATASETS", "RES-HF-DATASET-CARDS", "RES-PANDAS-DOCS"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Scoping, data sourcing and preparation

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m07-capstone/m07-l01-scoping-data-sourcing-and-preparation/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M05-L04 (hyperparameter tuning and class imbalance) and M05-L06 (PCA); you also need basic pandas and the idea of a train/test split. Recommended: CX-L01 (Git), so that you can keep your project under version control from day one. This is the first lesson of the capstone project (M07-L01 to M07-L04).*

## How to follow this lesson
Every lesson in this course can be followed in three ways. Choose the one that suits you. You can change your choice at any time.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz, with answers, is near the end of this page.
2. **Run the exercises in your browser.** Not available for this lesson: it needs libraries (pandas and scikit-learn), and the in-browser runner is for lessons that use only standard Python. For this lesson, use option 3.
3. **Run the full notebook (needed for the exercises).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python with pandas and scikit-learn installed). Jupyter is free notebook software. Colab already has the libraries.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to write a project scope (problem, users, target variable, success metric with a baseline, constraints, ethical risks) and check it against a scoping checklist.
2. You will be able to choose a data source and record its origin, licence and known limitations in a short datasheet, preferring synthetic or library-bundled data.
3. You will be able to prepare a dataset reproducibly: find missing values, duplicates and leakage columns, and split train and test sets with a fixed seed before any fitting.

## Why it matters
Here is an invented story that happens in real life in many forms. A team wants to predict which loans will go unpaid. They build a model and it scores 99% on their test data. They are delighted, until the bank tries it on new applications and it is no better than guessing. What went wrong? One of the columns, a "collections status", was filled in by the bank *after* a customer missed payments. The column contained the answer. The model had learned to read the answer, not to predict it, and in real use that column does not exist yet.

Almost nothing in that story is about choosing a clever model. The mistakes happened before modelling: nobody wrote down what decision the prediction should help with, nobody asked when each column becomes known, and nobody checked what a trivial rule already scores. This lesson is about those steps. It starts the **capstone**: one small project that you carry from an idea to a documented, runnable demo over four lessons. Here you turn a vague idea into a scoped project and a clean, documented, leak-free dataset. In M07-L02 you pick a model, in M07-L03 you document it and in M07-L04 you put up a demo.

## Intuition first
A good project starts from a **decision**, not from a model. "I want to use a neural network" is a method looking for a problem. "A shop wants to warn customers whose order will probably arrive late" is a problem. We write it down as a *scope*: seven short answers.

| Item | The question it answers |
|---|---|
| **Decision** | What will someone do differently because of the prediction? |
| **User** | Who is that person, and when do they see the prediction? |
| **Target** | Which column do we predict (the *target variable*), and when does its true value become known? |
| **Metric** | Which number judges the model, and why that one? |
| **Baseline** | What does a trivial rule score on that metric? (A number.) |
| **Constraints** | Time, hardware, data we are allowed to use. |
| **Harms** | Who could be hurt by a wrong prediction, or by the data itself? |

The **baseline** deserves a word. Suppose 1 order in 10 is late. A "rule" that always says "on time" is right 90% of the time without learning anything. A model that scores 90% accuracy has therefore achieved nothing yet. Without a baseline number, no score means anything. When one outcome is rare, accuracy is a poor metric for the same reason: pick a metric that looks at the rare outcome.

Next, the **data**. Free to download does not mean free to use. Before you use a dataset, record its *origin* (who made it, where it lives), its *licence* (what you may do with it), whether it contains *personal data* (facts about identifiable people) and its *limitations*. A short note with these facts is a **datasheet** (the Hugging Face "dataset card" in *Go deeper* is a well-known format for the same idea). In this course we prefer data that raises no questions: small invented (*synthetic*) data that you generate yourself with a fixed seed, or datasets bundled inside a library after their licence has been checked.

Last, **preparation**. Three kinds of problem are common. *Missing values* are empty cells. *Duplicates* are the same row twice, which can put the same example in both the train and the test part. *Leakage* is information in the inputs that would not exist at prediction time, like the "collections status" above. And one rule ties everything together: **split into train and test sets first, with a fixed seed (a number that makes a random shuffle repeatable), and fit every scaler, imputer and model on the train part only.** The test set stays sealed until the final check in M07-L02.

![Five boxes from left to right: 1 Scope, 2 Data and datasheet, 3 Check for missing values, duplicates and leakage, 4 Split with a seed, 5 Fit on the train rows only. A thick bar between boxes 4 and 5 is labelled "test set sealed". A dashed arrow runs from box 5 back to box 1.](project-start.svg)

**Text description of the diagram.** Five steps in a row. Step 1, Scope: decision, user, target, metric, baseline number, constraints, harms. Step 2, Data: choose a source and write the datasheet (origin, licence, personal data, limitations). Step 3, Check: missing values, duplicate rows, leakage columns. Step 4, Split: train and test, stratified, with a fixed seed, before anything is fitted. A thick vertical bar after step 4 is labelled "test set sealed". Step 5, Fit: scalers, imputers and models learn from the train rows only. A dashed arrow from step 5 back to step 1 says that a surprise later, for example a leak, may send you back to the scope.

## Worked example
The worked example uses a *different* project from the exercises: a crop-yield category for smallholder plots, and scikit-learn's bundled wine data. The notebook contains the same steps. The output under each block is what Python really printed.

### Step 1 -- write the scope
Each line of the scope answers one question from the table. The *metric* here is *macro F1*: it computes the F1 score (a number between 0 and 1 that balances catching cases against false alarms) for each class and averages them, so that a small class counts as much as a large one. The numbers in the scope are invented.

```python
crop_scope = {
    "decision": "which plots get a visit from an extension officer before sowing",
    "user": "extension officers of a farmer cooperative",
    "target": "yield_class of one plot in one season: low, medium or high",
    "metric": "macro F1 (the average of the F1 scores of the three classes), because all three classes, including the small low class, count equally",
    "baseline": "always predict the most common class: macro F1 about 0.2 (illustrative number)",
    "constraints": "runs on a laptop; uses only facts known before sowing; no farmer names",
    "harms": "a wrong 'high' could keep help away from a plot that needs it; check results by region",
}
for key, value in crop_scope.items():
    print(f"{key:11} {value}")
```

```text
decision    which plots get a visit from an extension officer before sowing
user        extension officers of a farmer cooperative
target      yield_class of one plot in one season: low, medium or high
metric      macro F1 (the average of the F1 scores of the three classes), because all three classes, including the small low class, count equally
baseline    always predict the most common class: macro F1 about 0.2 (illustrative number)
constraints runs on a laptop; uses only facts known before sowing; no farmer names
harms       a wrong 'high' could keep help away from a plot that needs it; check results by region
```

Read the scope as a checklist. Every item has an answer, the baseline is a number, and the harms line names a real consequence. A weak scope would say "Predict yield with high accuracy" and nothing else.

### Step 2 -- choose the data and write its datasheet
We use the wine recognition data that comes inside scikit-learn: 178 wines described by 13 chemical measurements, from 3 cultivars (grape varieties). It is bundled, so nothing is downloaded.

```python
from sklearn.datasets import load_wine

wine = load_wine(as_frame=True)          # bundled with scikit-learn: nothing is downloaded
X_wine, y_wine = wine.data, wine.target
print("rows, columns:", X_wine.shape)
print("first columns:", list(X_wine.columns[:4]))
print("classes:", [str(name) for name in wine.target_names])
```

```text
rows, columns: (178, 13)
first columns: ['alcohol', 'malic_acid', 'ash', 'alcalinity_of_ash']
classes: ['class_0', 'class_1', 'class_2']
```

Before using it, the datasheet records the facts. The licence line is not a guess: the original source, the UCI Machine Learning Repository, states on its page for this dataset that it is licensed under CC BY 4.0, and the course checked that on 2026-11-20 (the catalogue entry for the scikit-learn toy datasets records the evidence). CC BY 4.0 allows reuse if you credit the source. Not every bundled dataset is like this; for example, we do not use scikit-learn's diabetes dataset in this course, because we could not observe a licence for it.

```python
datasheet = {
    "name": "Wine recognition data (178 wines, 13 chemical measurements, 3 cultivars)",
    "origin": "UCI Machine Learning Repository; bundled with scikit-learn as load_wine",
    "licence": "CC BY 4.0 (stated on the UCI page for this dataset); credit the source",
    "personal data": "none: measurements of wine samples, no people",
    "collected": "chemical analysis of wines from one region in Italy, from three cultivars",
    "limitations": "only 178 rows; one region; says nothing about wines from other places",
    "our use": "learning how to prepare and split data; not for real wine decisions",
}
for field, text in datasheet.items():
    print(f"{field:14} {text}")
```

```text
name           Wine recognition data (178 wines, 13 chemical measurements, 3 cultivars)
origin         UCI Machine Learning Repository; bundled with scikit-learn as load_wine
licence        CC BY 4.0 (stated on the UCI page for this dataset); credit the source
personal data  none: measurements of wine samples, no people
collected      chemical analysis of wines from one region in Italy, from three cultivars
limitations    only 178 rows; one region; says nothing about wines from other places
our use        learning how to prepare and split data; not for real wine decisions
```

If you use your own data later, it must pass the same test: you can state the origin and the licence, it has no personal data, and you are allowed to share it. If you cannot fill in a line of the datasheet, do not use that dataset.

### Step 3 -- look for problems before any modelling
Three checks come first. The wine data is tidy:

```python
print("missing values:", int(X_wine.isna().sum().sum()))
print("duplicate rows:", int(X_wine.duplicated().sum()))
print("class counts:", y_wine.value_counts().sort_index().to_dict())
```

```text
missing values: 0
duplicate rows: 0
class counts: {0: 59, 1: 71, 2: 48}
```

Real data is rarely this tidy. This table of 8 farm plots has planted problems (the numbers are invented). The `harvest_kg` column is the weight harvested, which is only known after the season.

```python
plots = pd.DataFrame({
    "plot_id": [1, 2, 3, 3, 4, 5, 6, 7],
    "rain_mm": [620, 480, 710, 710, np.nan, 530, 690, 450],
    "soil": ["clay", "sand", "loam", "loam", "clay", None, "loam", "sand"],
    "harvest_kg": [410, 220, 530, 530, 300, 260, 480, 190],
    "yield_class": ["medium", "low", "high", "high", "medium", "low", "high", "low"],
})
print("missing values per column:")
print(plots.isna().sum())
print("duplicate rows:", int(plots.duplicated().sum()))
```

```text
missing values per column:
plot_id        0
rain_mm        1
soil           1
harvest_kg     0
yield_class    0
dtype: int64
duplicate rows: 1
```

`isna()` marks every empty cell and `sum()` counts them per column. `duplicated()` marks a row that is identical to an earlier one. Now remove the duplicate and look at the harvest weight for each class:

```python
plots_dedup = plots.drop_duplicates()
print("rows before and after:", len(plots), len(plots_dedup))
print(plots_dedup.groupby("yield_class")["harvest_kg"].agg(["min", "max"]))
```

```text
rows before and after: 8 7
             min  max
yield_class          
high         480  530
low          190  260
medium       300  410
```

`drop_duplicates()` keeps the first copy of each repeated row, so the table has 7 rows. Look at the second table. Every `low` plot has a smaller harvest than every `medium` plot, and every `medium` plot a smaller harvest than every `high` plot. The yield class is the harvest weight in disguise, and the weight does not exist before the season. This is a **leakage column**. A reliable test is to ask for every column: *will we know this value at the moment we want to predict?* If not, drop it, however good it makes the scores look.

### Step 4 -- split first, with a seed
We set aside 20% of the rows as the **test set** before doing anything else. *Stratified* means that every class has about the same share in both parts, which matters most when a class is rare. `random_state` is the seed.

```python
from sklearn.model_selection import train_test_split

X_tr, X_te, y_tr, y_te = train_test_split(X_wine, y_wine, test_size=0.2, stratify=y_wine, random_state=7)
print("train rows:", len(X_tr), "| test rows:", len(X_te))
print("share of class 0 in all, train, test:",
      round(float((y_wine == 0).mean()), 3), round(float((y_tr == 0).mean()), 3), round(float((y_te == 0).mean()), 3))
again = train_test_split(X_wine, y_wine, test_size=0.2, stratify=y_wine, random_state=7)[1]
print("same seed gives the same test rows:", list(again.index) == list(X_te.index))
```

```text
train rows: 142 | test rows: 36
share of class 0 in all, train, test: 0.331 0.331 0.333
same seed gives the same test rows: True
```

178 rows give 142 train and 36 test rows. The class-0 share is 0.331 in all rows, 0.331 in the train part and 0.333 in the test part: almost identical. The same seed gives exactly the same test rows, which is what makes a project reproducible.

### Step 5 -- fit preprocessing on the train rows only
A *scaler* puts every column on a similar scale: it subtracts a mean and divides by a spread. The mean and the spread must be learned from the train rows (`fit`), then applied to the test rows (`transform`). If the scaler also saw the test rows, information from the test set would leak into the preparation, and the final score would be too optimistic.

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler().fit(X_tr)            # learn the mean and spread from the TRAIN rows only
train_scaled = scaler.transform(X_tr)
test_scaled = scaler.transform(X_te)           # only apply it to the test rows
print("alcohol, mean after scaling (train):", round(float(train_scaled[:, 0].mean()), 3) + 0.0)
print("alcohol, mean after scaling (test): ", round(float(test_scaled[:, 0].mean()), 3) + 0.0)
```

```text
alcohol, mean after scaling (train): 0.0
alcohol, mean after scaling (test):  0.148
```

The train mean is 0 by construction. The test mean is 0.148, not 0, and that is correct: the test rows are "new" data that the scaler has not seen. If you ever see exactly 0 on the test part, you probably fitted on it.

### Step 6 -- your own project scope
Copy this template into a text file for your own capstone idea, and fill it in as far as you can now. The next lessons build on it.

```text
Decision:     what will someone do differently because of the prediction?
User:         who is that person?
Target:       the column to predict, and when it becomes known
Metric:       the number that judges the model (and why this one)
Baseline:     the score of a trivial rule, as a number
Constraints:  time, hardware, data you may use
Harms:        who could be hurt by a wrong prediction or by the data itself?
Data:         source, licence, personal data (yes/no), known limitations
```

## Exercises
Do these in the notebook (option 3 above). Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check shows an error. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know a name: run the earlier cells first, or your cell stopped before it created the name. When your answer is right, the check prints `Correct!`.

The exercises use invented late-delivery data. The first code cell of the exercises creates a table `orders` with 1,025 rows and these columns: `order_id` (a number that labels the order), `distance_km`, `n_items`, `is_rush` (1 if rush delivery was paid for), `weight_kg` (sometimes missing), `carrier` (north, south or east; sometimes missing), `refund_issued` (1 if the customer got a refund) and `late` (1 if the order arrived late: the target).

### Warm-up
**A scope checker.** Write `check_scope(scope)`. It receives a dictionary and returns a list of problem texts, in the order of the list `REQUIRED` (decision, user, target, metric, baseline, constraints, harms):

- `"missing: <key>"` if the key is absent, or its value is not text, or the text is empty after removing spaces at both ends;
- `"vague: baseline"` if the baseline is present but contains no digit (a baseline must be a number).

Keys that are not in `REQUIRED` are ignored, and a complete scope returns `[]`. The check tries your function on several scopes, including empty and incomplete ones.

### Practice
**A cleaning report.** Write `clean(df)`. It returns two things: a copy of the table without exact duplicate rows (keep the first copy), and a dictionary that maps each column name to its number of missing values **in the cleaned table**, only for columns with at least one missing value. It must not change the original table.

### Challenge
**Remove the leak, then split.** Two parts. First, decide which column of `orders` is a leakage column for the task "predict, at the moment an order is placed, whether it will arrive late", and set `leak_col` to its name. A column that is strongly linked to `late` is not automatically leakage; ask when its value becomes known. Second, write `make_split(df, target, drop_cols, seed)`: it removes the columns in `drop_cols`, makes a stratified 80/20 split of the rows (stratified on the `target` column) with the given seed, and returns `(train, test)`, both still containing the target. It must not change `df`. The check looks at sizes, overlap, class shares, repeatability and a second, tiny table, so a split that is not stratified or ignores the seed will be caught.

## Common mistakes

### Starting from a model
**What happens:** the project begins with "I will use a neural network" and ends with a result nobody can use. **Why:** a method does not say what decision it supports, who uses it or what score is good enough. **Fix:** write the scope first. If you cannot name the decision and the user, you do not have a project yet.

### Using any data you can find
**What happens:** you download a spreadsheet, build a model, and later cannot share the project because the licence forbids it, or because the file contains personal data. **Why:** being easy to download says nothing about the right to reuse. **Fix:** fill in the datasheet before you start: origin, licence, personal data, limitations. Prefer synthetic or library-bundled data with a checked licence.

### Preparing the whole dataset before splitting
**What happens:** you scale or fill in missing values on all rows, then split, and the test score looks better than it will be in real use. **Why:** the mean, spread or fill-in value was learned partly from the test rows. **Fix:** split first with a seed, fit every preparation step on the train rows only, and apply it to the test rows.

### Trusting a column recorded after the outcome
**What happens:** one column makes the model look almost perfect. **Why:** it was filled in because of the outcome (a customer review of a delivery, a cancellation reason, a harvest weight), so it will not exist at prediction time. **Fix:** for every column ask when its value becomes known. A column that is merely strongly linked to the target is fine if it is known in time; one that is only known afterwards is not.

### Judging by accuracy alone
**What happens:** "90% accurate!" for a model that has learned nothing. **Why:** if 1 order in 10 is late, always saying "on time" already scores 90%. **Fix:** compute the baseline first, write it in the scope, and choose a metric that looks at the rare outcome.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A project scope says only: "Predict late orders with high accuracy." Which set of items is still missing?

- **A.** The programming language and the library
- **B.** The decision the prediction supports, who uses it, a baseline number to beat and the possible harms
- **C.** Only the model type, for example a random forest
- **D.** Only a bigger dataset

<details><summary>Show answer</summary>

**Answer:** B. The decision the prediction supports, who uses it, a baseline number to beat and the possible harms

A scope answers why and for whom before it says how. "High accuracy" names no decision, no user, no baseline (what a trivial rule already scores), no constraints and no harms. The language, the library and the model type are choices you make later, and more data does not fix a missing question.

</details>

**Question 2.** A shop has 500 orders and 50 of them are late. A rule that always predicts "on time" is the baseline. What does this code print?

```python
n_orders = 500
n_late = 50
print((n_orders - n_late) / n_orders)
```

<details><summary>Show answer</summary>

**Answer:** `0.9`

The do-nothing rule is right for every order that is not late: 450 of 500, which is 0.9. A model with 90% accuracy has therefore learned nothing yet. This is why a scope must state the baseline, and why accuracy is a poor metric when one class is rare.

</details>

**Question 3.** Which of these should a dataset's datasheet record? (choose three)

- **A.** Where the data comes from (its origin)
- **B.** Its licence: what you may do with it
- **C.** Whether it contains personal data
- **D.** The accuracy your favourite model will reach

<details><summary>Show answer</summary>

**Answer:** A. Where the data comes from (its origin) and B. Its licence: what you may do with it and C. Whether it contains personal data

A datasheet describes the data, not a model: origin, licence, personal data, how it was collected and what it cannot tell you. A model score belongs in the results, and it depends on the model you choose later.

</details>

**Question 4.** True or false: it is fine to fit a scaler on the whole dataset first and split into train and test afterwards.

<details><summary>Show answer</summary>

**Answer:** False

The scaler would learn the mean and spread of the test rows too, so information from the test set leaks into the preparation and the test score becomes too optimistic. Split first, fit the scaler on the train rows only, then apply it to the test rows.

</details>

**Question 5.** At the start of each month, you want to predict whether an existing customer will cancel during that month. Which column is a leakage column?

- **A.** plan_type
- **B.** months_as_customer
- **C.** support_tickets_last_year
- **D.** cancellation_reason
- **E.** monthly_fee

<details><summary>Show answer</summary>

**Answer:** D. cancellation_reason

A cancellation reason is only recorded after the customer has cancelled, so it does not exist at the moment we want to predict. A model would look excellent in testing and fail in real use. The other columns are known at the start of the month.

</details>


## Go deeper
- [scikit-learn: Toy datasets](https://scikit-learn.org/stable/datasets/toy_dataset.html) -- scikit-learn developers; free public documentation, no account needed. Describes the small datasets that come inside the library, with the origin of each one. The library and its documentation are BSD-licensed, but data licences differ from dataset to dataset (the wine data is CC BY 4.0 via the UCI repository), so check each dataset before you reuse it.
- [Hugging Face Hub documentation: Dataset Cards](https://huggingface.co/docs/hub/datasets-cards) -- Hugging Face; free public documentation, no account needed to read it. A widely used format for describing a dataset: what it contains, its licence and its limits. Use it as a model for your own datasheet; it is written for datasets hosted on the Hub, so you can ignore the Hub-specific metadata.
- [pandas documentation: Getting started](https://pandas.pydata.org/docs/getting_started/index.html) -- pandas development team; free public documentation, no account needed. Short introductions to tables, selecting data and handling missing values, if you want to practise the table skills used in this lesson.
