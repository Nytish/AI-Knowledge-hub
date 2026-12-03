---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M04-L07"
title: "Classification metrics: confusion matrix, precision, recall, F1"
module: "M04"
objectives:
  - "You will be able to build a confusion matrix and compute precision, recall and F1 by hand from its four counts."
  - "You will be able to show with a majority-class baseline why accuracy misleads on imbalanced data and report recall for the rare class instead."
  - "You will be able to choose between precision and recall for a given scenario and find a decision threshold that meets a recall target on validation data."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M04-L04"]
outcomes: ["OUT-M04-04"]
context_example: {region: india, description: "Flagging loan defaulters when only about 5 in 100 borrowers default (synthetic, imbalanced): missing a defaulter is costly, but so is refusing good borrowers."}
resources: ["RES-SKLEARN-MODEL-EVALUATION", "RES-SKLEARN-EX-CONFUSION-MATRIX"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Classification metrics: confusion matrix, precision, recall, F1

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m04-supervised-learning/m04-l07-classification-metrics-confusion-matrix-precisio/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M04-L04 (logistic regression, predicted probabilities and thresholds). Recommended first: M03-L05 (train, validation and test splits).*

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
1. You will be able to build a confusion matrix and compute precision, recall and F1 by hand from its four counts.
2. You will be able to show with a majority-class baseline why accuracy misleads on imbalanced data and report recall for the rare class instead.
3. You will be able to choose between precision and recall for a given scenario and find a decision threshold that meets a recall target on validation data.

## Why it matters
A lender builds a model to flag borrowers who will default on their loan. In the lender's records only about 5 borrowers in 100 default. The model's report says: "accuracy 95%". Sounds excellent. But now consider a "model" that does not look at the borrower at all and simply says **"will repay"** for everybody. It is right for the 95 who repay and wrong for the 5 who default: its accuracy is also 95%, and it catches **no defaulter at all**.

When one class is much rarer than the other (we call this **imbalanced** data), plain accuracy hides what you care about. The same happens in medical screening, fraud detection and faulty-part detection: the interesting class is the rare one. This lesson gives you the tools to judge a classifier honestly: the **confusion matrix** (a table that counts each kind of right and wrong answer), **precision**, **recall** and **F1**, and how to move the **decision threshold** to trade one kind of mistake for the other. It closes the supervised-learning module and prepares model selection in M05.

## Intuition first
Take 100 borrowers. 8 of them will really default. The model flags 6 borrowers as "will default". Four of the flagged borrowers really default, and two do not. Now sort every borrower into **one of four boxes**, by comparing what the model said with what really happened. We call defaulters the **positive** class (the thing we are looking for) and repaying borrowers the **negative** class.

- **Caught** (true positive, TP): the model flagged a borrower who really defaults. Here: 4.
- **False alarm** (false positive, FP): the model flagged a borrower who repays. Here: 2.
- **Missed** (false negative, FN): the model did not flag a borrower who defaults. Here: 8 - 4 = 4.
- **Correctly cleared** (true negative, TN): the model did not flag a borrower who repays. Here: 100 - 4 - 2 - 4 = 90.

![A two-by-two table. Rows: actually repaid and actually defaulted. Columns: model says repaid and model says default. Cells: 90 correctly cleared (TN), 2 false alarms (FP), 4 missed defaulters (FN), 4 caught defaulters (TP).](confusion-boxes.svg)

**Text description of the diagram.** A table with two rows and two columns. The rows are the truth: "actually repaid (0)" on top and "actually defaulted (1)" below. The columns are the model's answer: "model says repaid (0)" on the left and "model says default (1)" on the right. Top left: 90, correctly cleared (TN). Top right: 2, false alarm (FP). Bottom left: 4, missed defaulter (FN). Bottom right: 4, caught defaulter (TP). The two correct boxes (TN and TP) are grey with solid borders; the two mistakes (FP and FN) are white with dashed borders. Notes under the table say: precision looks at the flagged column (4 of 6), recall looks at the actually-defaulted row (4 of 8), and accuracy counts the two correct boxes (94 of 100). This is the layout that scikit-learn uses: rows are the true labels and columns the predictions.

Each metric is a sentence about these boxes:

- **Accuracy**: of all borrowers, how many did the model get right? (94 of 100.)
- **Precision**: of the borrowers the model *flagged*, how many were really defaulters? "When it raises the alarm, how often is it right?" (4 of 6.)
- **Recall**: of the borrowers who *really defaulted*, how many did the model find? "How much of the real danger did it catch?" (4 of 8.)
- **F1**: a single number that is high only when precision *and* recall are both high.

The two kinds of mistake cost different things. For a lender, a missed defaulter loses money, while a false alarm refuses a good customer. For **cancer screening**, a missed malignant tumour is far worse than a false alarm that leads to another test, so **recall** matters most. For a **spam filter**, a real email sent to the spam folder (a false alarm) annoys users more than one spam message reaching the inbox, so **precision** matters most. Which metric to favour is a decision about costs, not a mathematical one.

## Worked example
We use made-up borrowers from a second lender whose records are generated with a fixed seed (anonymous numeric features, about 9 defaulters in 100). We split them into train, validation and test parts: the model learns from the train part, we judge it and choose settings on the validation part, and we look at the test part only once at the end. The exercises use a different lender's data and different numbers, so nothing here gives away their answers. The text under each block is what Python really printed. Plots appear in the notebook; the lesson page gives the numbers and a description instead.

### Setup (first notebook cell)
The notebook's first cell loads the libraries (the data is generated inside the steps below):

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer, make_classification
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (ConfusionMatrixDisplay, accuracy_score, classification_report, confusion_matrix,
                             f1_score, precision_recall_curve, precision_score, recall_score)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

np.random.seed(0)
```

### Step 1 -- the data and the three splits
`make_classification` generates a classification data set. `weights=[0.92]` asks for about 92% of the borrowers in class 0 (repaid) and the rest in class 1 (default); the generator also flips a few labels at random, so the real share differs a little.

```python
X, y = make_classification(n_samples=3000, n_features=8, n_informative=4, n_redundant=0,
                           weights=[0.92], flip_y=0.02, class_sep=0.8, random_state=7)
print("repaid and defaulted overall:", np.bincount(y))

X_rest, X_test, y_rest, y_test = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
X_train, X_val, y_train, y_val = train_test_split(X_rest, y_rest, test_size=0.25, random_state=0, stratify=y_rest)
print("train, validation, test sizes:", len(y_train), len(y_val), len(y_test))
print("defaulters in each:", y_train.sum(), y_val.sum(), y_test.sum())
```

```text
repaid and defaulted overall: [2739  261]
train, validation, test sizes: 1575 525 900
defaulters in each: 137 46 78
```

`np.bincount` counts how many times each whole number 0, 1, 2, ... occurs.

About 8.7% of the borrowers default. `stratify` keeps that share about the same in the three parts.

### Step 2 -- the four boxes and the metrics by hand
First the 100-borrower story of the diagram, with plain Python. Each formula is a ratio of boxes.

```python
caught, false_alarm, missed, cleared = 4, 2, 4, 90      # TP, FP, FN, TN
acc = (caught + cleared) / (caught + false_alarm + missed + cleared)
prec = caught / (caught + false_alarm)
rec = caught / (caught + missed)
f1_by_hand = 2 * prec * rec / (prec + rec)
print("accuracy: ", round(acc, 3))
print("precision:", round(prec, 3))
print("recall:   ", round(rec, 3))
print("F1:       ", round(f1_by_hand, 3))
```

```text
accuracy:  0.94
precision: 0.667
recall:    0.5
F1:        0.571
```

Accuracy looks fine at 0.94 while recall is only 0.5: half of the real defaulters slipped through. F1 (0.571) lies between the two but closer to the lower one: it is the *harmonic mean* of precision and recall, 2PR / (P + R), which punishes a big gap between them.

### Step 3 -- a baseline that never flags anyone
`DummyClassifier(strategy="most_frequent")` always predicts the most common class. It is the model to beat. We fit it and a logistic regression (M04-L04) on the train part and compare them on the **validation** part.

```python
baseline = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
model = LogisticRegression(max_iter=1000).fit(X_train, y_train)

for name, m in [("never flag anyone", baseline), ("logistic regression", model)]:
    pred = m.predict(X_val)
    print(f"{name:20s} accuracy {accuracy_score(y_val, pred):.3f}   recall of defaulters {recall_score(y_val, pred):.3f}")
```

```text
never flag anyone    accuracy 0.912   recall of defaulters 0.000
logistic regression  accuracy 0.931   recall of defaulters 0.283
```

The do-nothing baseline has an accuracy of 0.912 and recall 0.000: it already looks "91% accurate" while catching nobody. The logistic regression has a higher accuracy (0.931), but the real news is its recall of defaulters, 0.283: it finds about 28% of them. Accuracy moved only from 0.912 to 0.931 while recall moved from 0 to 0.28, which is why we report recall for the rare class. And 0.28 is still low: we can improve it in Step 6.

### Step 4 -- the confusion matrix
`confusion_matrix(true, predicted)` counts the boxes. In scikit-learn **rows are the true classes and columns are the predicted classes**, in the order 0, 1. So the layout is the same as the diagram: top left TN, top right FP, bottom left FN, bottom right TP. `ravel()` flattens the table in that order.

```python
pred_val = model.predict(X_val)
cm = confusion_matrix(y_val, pred_val)
print(pd.DataFrame(cm, index=["actually repaid", "actually defaulted"], columns=["says repaid", "says default"]))
tn, fp, fn, tp = cm.ravel()
print("TN, FP, FN, TP:", tn, fp, fn, tp)
print("baseline matrix:")
print(confusion_matrix(y_val, baseline.predict(X_val)))
```

```text
                    says repaid  says default
actually repaid             476             3
actually defaulted           33            13
TN, FP, FN, TP: 476 3 33 13
baseline matrix:
[[479   0]
 [ 46   0]]
```

The baseline's matrix has a whole column of zeros: it never says "default", so every defaulter is a miss. `ConfusionMatrixDisplay` (next cell) draws the same table as a heat map; the printed table above is its text version.

**Spot the error.** A classmate says: "`cm[0, 1]` is the number of missed defaulters". Is that right?

<details><summary>Show answer</summary>

No. `cm[0, 1]` is row 0 (actually repaid), column 1 (model says default): a **false alarm**. The missed defaulters are in row 1 (actually defaulted), column 0 (model says repaid): `cm[1, 0]`. Rows are the truth, columns the prediction.

</details>

The heat map version of the same table (darker means more borrowers; the counts are written in each cell, so the colour is only a help):

```python
fig, ax = plt.subplots(figsize=(4.5, 4))
ConfusionMatrixDisplay(cm, display_labels=["repaid", "default"]).plot(cmap="Greys", ax=ax, colorbar=False)
ax.set_title("Validation: rows = truth, columns = prediction")
plt.show()
```

### Step 5 -- precision, recall and F1 from scikit-learn
scikit-learn has a function for each metric, and `classification_report` prints them for both classes. The numbers must match the by-hand formulas applied to the four counts of Step 4.

```python
print("precision:", round(precision_score(y_val, pred_val), 3), "  by hand:", round(tp / (tp + fp), 3))
print("recall:   ", round(recall_score(y_val, pred_val), 3), "  by hand:", round(tp / (tp + fn), 3))
print("F1:       ", round(f1_score(y_val, pred_val), 3))
print()
print(classification_report(y_val, pred_val, target_names=["repaid", "default"]))
```

```text
precision: 0.812   by hand: 0.812
recall:    0.283   by hand: 0.283
F1:        0.419

              precision    recall  f1-score   support

      repaid       0.94      0.99      0.96       479
     default       0.81      0.28      0.42        46

    accuracy                           0.93       525
   macro avg       0.87      0.64      0.69       525
weighted avg       0.92      0.93      0.92       525
```

The row `default` of the report is the one for our positive class: its precision, recall and F1 are the numbers above. The row `repaid` gives the same metrics with the repaying class treated as positive; with about 91% of the borrowers in it, it looks excellent and tells you little. `support` is the number of true borrowers of each class.

### Step 6 -- moving the threshold
A logistic regression outputs a probability of default; by default it flags a borrower when the probability is above 0.5. A **lower threshold** flags more borrowers: it catches more defaulters (recall goes up) but also raises more false alarms (precision goes down). Suppose the lender wants to catch **at least 75%** of defaulters. We sweep the threshold on the **validation** part, not the test part.

```python
scores = model.predict_proba(X_val)[:, 1]      # probability of default for each validation borrower
print("threshold  flagged  recall  precision")
for t in [0.5, 0.4, 0.3, 0.2, 0.15, 0.1, 0.05]:
    flagged = (scores >= t).astype(int)
    print(f"{t:9.2f} {flagged.sum():8d} {recall_score(y_val, flagged):7.3f} {precision_score(y_val, flagged):10.3f}")
```

```text
threshold  flagged  recall  precision
     0.50       16   0.283      0.812
     0.40       25   0.370      0.680
     0.30       37   0.522      0.649
     0.20       59   0.652      0.508
     0.15       81   0.783      0.444
     0.10      110   0.826      0.345
     0.05      189   0.891      0.217
```

Read down the table: as the threshold falls, more borrowers are flagged, recall climbs from 0.283 to 0.891, and precision falls from 0.812 to 0.217. No threshold is best in general; it depends on the cost of each kind of mistake.

Now pick the **highest** threshold from a list that still reaches the recall target on the validation part (a higher threshold means fewer false alarms), and only then look at the test part, once.

```python
target = 0.75
grid = [0.5, 0.4, 0.3, 0.2, 0.15, 0.1, 0.05]
meets = [t for t in grid if recall_score(y_val, (scores >= t).astype(int)) >= target]
chosen = max(meets)
print("thresholds that reach the target on validation:", meets)
print("chosen threshold:", chosen)

test_scores = model.predict_proba(X_test)[:, 1]
for label, t in [("default 0.5", 0.5), ("chosen", chosen)]:
    flagged = (test_scores >= t).astype(int)
    print(f"{label:12s} threshold {t:.2f}: test recall {recall_score(y_test, flagged):.3f}, test precision {precision_score(y_test, flagged):.3f}")
```

```text
thresholds that reach the target on validation: [0.15, 0.1, 0.05]
chosen threshold: 0.15
default 0.5  threshold 0.50: test recall 0.321, test precision 0.735
chosen       threshold 0.15: test recall 0.718, test precision 0.333
```

Thresholds 0.15, 0.1 and 0.05 reach the 75% target on validation, and 0.15 is the highest of them. On the untouched test part, the default threshold 0.5 finds 32% of the defaulters (precision 0.735), while the chosen 0.15 finds 72% (precision 0.333): recall more than doubles, and about two of every three borrowers flagged are false alarms. The test recall (0.718) differs from the validation recall (0.783) because the test part is a different sample of borrowers; the test number is the honest one to report. Had we picked the threshold by looking at the test part, the reported result would be optimistic.

### Step 7 -- the precision-recall curve
`precision_recall_curve` computes precision and recall at every possible threshold. We plot validation precision against recall and mark the chosen threshold with a labelled black diamond. The table of Step 6 is the text version of this curve.

```python
precision_curve, recall_curve, _ = precision_recall_curve(y_val, scores)
chosen_flags = (scores >= chosen).astype(int)
fig, ax = plt.subplots(figsize=(5.5, 4))
ax.plot(recall_curve, precision_curve, color="black")
ax.plot(recall_score(y_val, chosen_flags), precision_score(y_val, chosen_flags), "D", color="black", markersize=9)
ax.annotate(f"chosen threshold {chosen}", (recall_score(y_val, chosen_flags), precision_score(y_val, chosen_flags)),
            textcoords="offset points", xytext=(12, 8))
ax.set_xlabel("recall"); ax.set_ylabel("precision"); ax.set_title("Precision-recall curve (validation)")
plt.show()
```

The curve tends to slope down from left to right (it is jagged, because each threshold adds whole borrowers): to find more defaulters you accept lower precision. The diamond shows where the chosen threshold sits on it.

### Step 8 -- which class is "positive"? (breast-cancer data)
scikit-learn's metrics treat **class 1 as positive** by default (`pos_label=1`). In the bundled breast-cancer data (a copy of a research data set; this is a teaching example, **not medical advice**), class 0 is *malignant* and class 1 is *benign*. So the default would measure how well we find the *benign* tumours.

```python
bc = load_breast_cancer()
print("class names:", bc.target_names.tolist(), " counts:", np.bincount(bc.target))
Xb_train, Xb_test, yb_train, yb_test = train_test_split(bc.data, bc.target, test_size=0.3, random_state=0, stratify=bc.target)
bc_model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(Xb_train, yb_train)
pred_b = bc_model.predict(Xb_test)
print(confusion_matrix(yb_test, pred_b))
print("recall with the default positive class 1 (benign):", round(recall_score(yb_test, pred_b), 3))
print("recall of the malignant class (pos_label=0):      ", round(recall_score(yb_test, pred_b, pos_label=0), 3))
```

```text
class names: ['malignant', 'benign']  counts: [212 357]
[[ 61   3]
 [  4 103]]
recall with the default positive class 1 (benign): 0.963
recall of the malignant class (pos_label=0):       0.953
```

The two recalls differ. For screening, the question is how many *malignant* tumours were found, so you must say `pos_label=0`. Always check which label is positive before you read a metric. In the matrix, the first row and column are class 0 (malignant), so the malignant tumours that were missed are in row 0, column 1.

### The formulas in one place
With TP, FP, FN and TN the four counts:

- accuracy = (TP + TN) / (TP + FP + FN + TN)
- precision = TP / (TP + FP) (the flagged column)
- recall = TP / (TP + FN) (the actually-positive row); also called *sensitivity* or *true positive rate*
- F1 = 2 x precision x recall / (precision + recall), the **harmonic mean** of the two: it is 0 if either is 0, and it cannot be high unless both are.

Edge cases: if the model flags nobody, precision has a zero in the denominator, and scikit-learn warns and reports 0 unless you pass `zero_division`. To compare the scores of *all possible thresholds* with one number, people also use the ROC-AUC (the area under the ROC curve); we only mention it here and compare it with the precision-recall view in M05-L04.

## Exercises
Do these in the notebook (option 3 above): the exercises need the libraries, so they do not run in the in-browser runner. Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, or it stopped with an error before it finished. When your answer is right, the check prints `Correct!`.

### Warm-up

**Metrics from four counts.** A fraud filter was tested on 1,000 payments. The starter has the four counts of its confusion matrix, where "positive" means "fraud": `tp` (frauds caught), `fp` (honest payments flagged), `fn` (frauds missed) and `tn` (honest payments cleared). With plain Python, create:

- `precision`, `recall` and `f1` (F1 is the harmonic mean of precision and recall)
- `accuracy`

Use the four variables; do not type the results. Think first: which two counts make up the flagged group, and which two make up the real frauds?

### Practice

**The accuracy trap on loan data.** The starter generates 2,000 loan borrowers of which about 5% default (class 1) and splits them (`test_size=0.3`, `random_state=0`, `stratify=y`). Create:

- `dummy`: a fitted `DummyClassifier(strategy="most_frequent")`
- `logit`: a fitted `LogisticRegression(max_iter=1000)`
- `acc_dummy`, `recall_dummy`, `acc_logit`, `recall_logit`: accuracy and recall of defaulters (class 1) of each model on the **test** part
- `cm_logit`: the confusion matrix of the logistic regression on the test part

Think first: what accuracy and what recall do you expect from a model that says "repays" for everyone? Use the models; do not type the numbers.

### Challenge

**Find a threshold that catches 80% of defaulters.** A bank wants a rule that catches **at least 80% of defaulters**, with as few false alarms as possible. The starter has the same loan data as Practice, but the **test part is locked away**: you only get the training part, which it splits again into train and validation parts, and a logistic regression fitted on the train part. Using the **validation** part only, and the thresholds in `thresholds`, set:

- `best_threshold`: the **highest** threshold in `thresholds` for which the validation recall of defaulters is at least 0.8 (a borrower is flagged when the predicted probability of default is at least the threshold)
- `recall_at_best` and `precision_at_best`: the validation recall and precision at that threshold
- `n_false_alarms`: how many validation borrowers are false alarms at `best_threshold` (they repaid but were flagged)
- `n_false_alarms_lowest`: how many validation false alarms the **lowest** threshold in `thresholds` that still reaches recall 0.8 would give

Think first: why the highest rather than the lowest threshold that meets the target, which column of `predict_proba` is the probability of default, and which box of the confusion matrix (Step 4) counts false alarms? Use the variables; do not type the answers.

## Common mistakes

### Trusting accuracy on imbalanced data
**What happens:** the report says 95% accuracy and you think the model is excellent. **Why:** on data with 5% defaulters, predicting "repays" for everyone also scores about 95% and catches nobody (Step 3). **Fix:** always compare with a majority-class baseline, and report recall (and precision) for the rare class.

### Mixing up precision and recall
**What happens:** you quote a precision when the task needs recall, or the other way round. **Why:** both have TP on top and look alike. **Fix:** remember what the bottom is. Precision divides by everything the model *flagged* (TP + FP): "when it raises an alarm, how often is it right?". Recall divides by everything that was *really positive* (TP + FN): "how many of the real ones did it find?".

### Forgetting which label is positive
**What happens:** a screening model gets a good-looking recall, but it measures the wrong class. **Why:** scikit-learn metrics use `pos_label=1` by default, and in the bundled breast-cancer data 1 means *benign* (Step 8). **Fix:** say which class is the positive one, and pass `pos_label` when it is not 1.

### Reading the confusion matrix with rows and columns swapped
**What happens:** you call false alarms "misses" or the other way round. **Why:** in scikit-learn the rows are the true labels and the columns the predictions, the opposite of what some other tools or textbooks print. **Fix:** read the row first ("actually defaulted"), then the column ("model says repaid"), as in the spot-the-error question of Step 4.

### Choosing the threshold on the test set
**What happens:** you tune the threshold until the test score looks good, and report that score. **Why:** the test set helped to choose the threshold, so the score is optimistic. **Fix:** choose the threshold on a validation part and look at the test part once, as in Step 6 and the challenge.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Reading the table: rows are the true labels and columns the predicted labels. What does this code print?

```python
from sklearn.metrics import confusion_matrix
print(confusion_matrix([1, 0, 1, 1], [1, 0, 0, 1]))
```

<details><summary>Show answer</summary>

**Answer:** 

```text
[[1 0]
 [1 2]]
```

The true labels are 1, 0, 1, 1 and the predictions are 1, 0, 0, 1. Row 0 (actually 0): the one true 0 was predicted 0, so [1, 0]. Row 1 (actually 1): three true 1s, one predicted 0 (a miss) and two predicted 1 (caught), so [1, 2]. In order, the four numbers are TN = 1, FP = 0, FN = 1, TP = 2.

</details>

**Question 2.** Which sentence describes the precision of a loan-default model, where "default" is the positive class?

- **A.** Of the borrowers the model flagged as likely to default, the share who really default
- **B.** Of the borrowers who really default, the share the model flagged
- **C.** Of all borrowers, the share the model classified correctly
- **D.** The share of borrowers who default

<details><summary>Show answer</summary>

**Answer:** A. Of the borrowers the model flagged as likely to default, the share who really default

Precision looks at the flagged group: TP / (TP + FP). The second option is recall. The third is accuracy. The fourth is just the base rate of defaults.

</details>

**Question 3.** A model has 95% accuracy on data in which 5% of the borrowers default. What can you conclude?

- **A.** The model is excellent, because 95% is high
- **B.** Nothing yet: a model that predicts "repays" for everyone also scores 95%, so you must check recall for the defaulters
- **C.** The model finds 95% of the defaulters
- **D.** The model is wrong 95% of the time

<details><summary>Show answer</summary>

**Answer:** B. Nothing yet: a model that predicts "repays" for everyone also scores 95%, so you must check recall for the defaulters

With 95% repayers, the do-nothing baseline already reaches 95% accuracy. Accuracy alone cannot tell the two apart. Compare against the baseline and look at the recall (and precision) of the rare class.

</details>

**Question 4.** You are building a screening tool for a serious illness, and a missed case is far worse than a false alarm that leads to a second test. Which metric do you prioritise, and what happens to the other when you lower the threshold to improve it? (A teaching scenario, not medical advice.)

- **A.** Precision; recall will then rise
- **B.** Recall of the illness class; precision will usually fall because more healthy people are flagged
- **C.** Accuracy; nothing else changes
- **D.** Precision; the number of missed cases will rise

<details><summary>Show answer</summary>

**Answer:** B. Recall of the illness class; precision will usually fall because more healthy people are flagged

When misses are the costly mistake, prioritise recall of the positive (illness) class. Lowering the threshold flags more people: recall goes up, but more healthy people are flagged too, so precision usually falls.

</details>

**Question 5.** True or false: if you lower the decision threshold of a probability model from 0.5 to 0.2, recall of the positive class can only stay the same or go up.

<details><summary>Show answer</summary>

**Answer:** True

Lowering the threshold flags every borrower that was flagged before and possibly more, so no real positive that was caught is lost: recall stays the same or rises. Precision usually falls because some of the extra flags are false alarms.

</details>

## Go deeper
- [scikit-learn User Guide 3.4: Metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. A long reference page. Read the parts on the confusion matrix and on precision, recall and F-measures; skip the many other metrics for now.
- [scikit-learn example: Evaluate the performance of a classifier with Confusion Matrix](https://scikit-learn.org/stable/auto_examples/model_selection/plot_confusion_matrix.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. A short worked example that draws confusion matrices (raw and normalised) for a classifier. Read it to see the plotting code; the data and model differ from ours.
- Data credit: the Breast Cancer Wisconsin (Diagnostic) data (scikit-learn `load_breast_cancer`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).
