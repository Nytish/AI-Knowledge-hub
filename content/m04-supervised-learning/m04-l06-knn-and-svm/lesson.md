---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M04-L06"
title: "KNN and SVM"
module: "M04"
objectives:
  - "You will be able to predict a k-nearest-neighbours label by hand by computing distances to labelled points and taking the majority of the k closest."
  - "You will be able to show with a Pipeline that scaling features changes and usually improves distance-based models, and explain why."
  - "You will be able to fit support vector classifiers with linear and RBF kernels, explain the margin and the role of C, and compare their test accuracy on curved data."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M04-L04", "M03-L04"]
outcomes: ["OUT-M04-06"]
context_example: {region: global, description: "Recognising a wine's cultivar from chemical measurements whose scales differ by hundreds of times (bundled wine data)."}
resources: ["RES-SKLEARN-NEIGHBORS", "RES-SKLEARN-SVM", "RES-SKLEARN-EX-CLASSIFIER-COMPARISON"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# KNN and SVM

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m04-supervised-learning/m04-l06-knn-and-svm/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M04-L04 (logistic regression and classification) and M03-L04 (scaling and feature engineering). Recommended first: M03-L05 (train/test splits).*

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
1. You will be able to predict a k-nearest-neighbours label by hand by computing distances to labelled points and taking the majority of the k closest.
2. You will be able to show with a Pipeline that scaling features changes and usually improves distance-based models, and explain why.
3. You will be able to fit support vector classifiers with linear and RBF kernels, explain the margin and the role of C, and compare their test accuracy on curved data.

## Why it matters
You have moved to a village and want to plant a crop. You do not know the soil, but you know the farms around you. If the three closest farms all grow rice and do well, you will probably grow rice too. You are, in a sense, **the average of your neighbours**. That is the whole idea of the **k-nearest-neighbours (KNN)** classifier: to label a new item, look at the *k* most similar labelled items and let them vote.

A second classic idea comes from geometry: if two classes sit in two groups, draw the **widest possible street** between them and say "left of the street is class A, right of it is class B". A **support vector machine (SVM)** does that, and a trick called a *kernel* lets the street bend into curves.

Both ideas depend on **distance**: how close two items are. Distances are only fair if all features are measured on comparable scales. In the bundled wine data, a wine's *proline* measurement is between 278 and 1680, while its *hue* is between 0.48 and 1.71: proline's numbers are hundreds of times larger, so left alone it would drown out nearly everything else. Seeing this problem and fixing it with a scaler inside a Pipeline is the most useful skill of this lesson.

## Intuition first
**KNN on paper.** Draw each labelled item as a point; the position comes from its features. For a new point, measure the distance to every labelled point, pick the *k* nearest and take a majority vote. With k = 1 you copy the single nearest neighbour; with a bigger k you average out the quirks of single points. The distance used here is the ordinary straight-line (**Euclidean**) distance: the square root of the sum of the squared differences in each feature. KNN has no training in the usual sense: `fit` just stores the labelled points, and all the work happens when you ask for a prediction.

**The size of k.** A small k (like 1) follows every wobble in the data, so it can memorise noise (overfitting). A huge k averages over so many points that it can no longer see local patterns (underfitting); at the extreme, k equal to the number of training points gives everyone the overall majority class.

**Units distort distance.** Suppose farms are described by soil pH (4.5 to 8.5) and annual rainfall in millimetres (200 to 1400). A difference of 1 in pH is a big change for a plant, but a difference of 1 mm of rain is nothing. Yet in the distance formula the rainfall differences are hundreds of times larger, so rainfall decides almost every distance and pH barely counts. The fix is to **scale** the features first (here with standardisation: subtract the mean and divide by the standard deviation, as in M03-L04), so that each feature has a comparable spread.

![Two groups of points, round white dots and grey squares, separated by a solid diagonal line with two dashed lines parallel to it on each side. The gap between the dashed lines is the street (the margin). Four points, two of each kind, touch the dashed lines and are circled by thick rings: the support vectors.](margin.svg)

**Text description of the diagram.** Round white dots are class A and grey squares are class B. A solid diagonal line runs between them. Two dashed lines run parallel to it, one on each side, so that together they mark out a street. Each dashed line touches the nearest points of one class; those four points (two dots, two squares) have thick rings around them and are the **support vectors**. The other points are far from the street and do not affect where the line goes.

**SVM: the widest street.** Among all lines that separate the two classes, the SVM picks the one with the widest empty street (the **margin**) around it. Only the points on the edge of the street, the support vectors, decide where the line goes; move any other point a little and nothing changes. Real classes often overlap, so a perfect street may not exist. The setting **C** says how strict to be: a *large* C punishes points inside the street or on the wrong side heavily, giving a narrow street that fits the training points closely; a *small* C tolerates a few such points in return for a wider street.

**Curved boundaries and kernels.** A straight street cannot separate one class that forms a ring around another. A **kernel** lets the SVM work with a richer notion of "similar". The *linear* kernel is the straight-line version. The **RBF kernel** (radial basis function) treats two points as similar when they are close, with similarity fading smoothly with distance. It lets the boundary bend around groups of points. A second setting, `gamma`, says how quickly that similarity fades; we leave it at its default here and tune it in M05-L04. You do not need any kernel mathematics.

## Worked example
We use made-up farms (soil pH, temperature, monthly rainfall) to see KNN, scaling and the effect of k, then two small generated point clouds for the SVM street and the curved boundary. The exercises use other data (bundled wine, two interleaving half-moons, and five hand-written points), so nothing here gives away their answers. The text under each block is what Python really printed. Plots appear in the notebook; the lesson page gives the numbers and a description instead.

### Setup (first notebook cell)
The notebook's first cell loads the libraries (the farm tables and point clouds are built inside the steps below):

```python
from collections import Counter

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine, make_blobs, make_circles, make_moons
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

np.random.seed(0)
```

### Step 1 -- KNN by hand on six farms
Six farms are described by their average temperature (degrees Celsius) and monthly rainfall (cm). Each grows either rice or millet. A new farm has temperature 28 and rainfall 8. Which crop would its 3 nearest neighbours suggest? First one distance by hand, using the formula: the square root of the sum of squared differences.

```python
farms = np.array([[22, 4], [24, 6], [27, 10], [31, 9], [32, 12], [26, 5]])   # temperature, rainfall
crop = np.array(["millet", "millet", "rice", "rice", "rice", "millet"])
new_farm = np.array([28, 8])

by_hand = np.sqrt((28 - 27) ** 2 + (8 - 10) ** 2)    # distance to the third farm (27, 10)
print("distance to the third farm:", round(by_hand, 2))

distances = np.sqrt(((farms - new_farm) ** 2).sum(axis=1))   # the same for all six farms at once
print("all six distances:", distances.round(2))
order = np.argsort(distances)          # farm numbers from nearest to farthest
print("nearest to farthest:", order)
nearest_crops = crop[order[:3]].tolist()
print("crops of the 3 nearest:", nearest_crops)
print("vote:", Counter(nearest_crops).most_common())
```

```text
distance to the third farm: 2.24
all six distances: [7.21 4.47 2.24 3.16 5.66 3.61]
nearest to farthest: [2 3 5 1 4 0]
crops of the 3 nearest: ['rice', 'rice', 'millet']
vote: [('rice', 2), ('millet', 1)]
```

`Counter` (from Python's built-in `collections` module: `from collections import Counter`) counts how often each item appears; `most_common()` lists the items from most to least frequent.

`np.argsort` returns the *positions* that would sort the distances, so `order[:3]` are the three closest farms (numbering starts at 0). Two of the three nearest grow rice, so 3-NN predicts **rice**. With k = 1 the answer is also rice, and with k = 5 the vote is 3 rice against 2 millet. Here all three agree, but in general the answer can change with k, which is why k is a setting you must choose.

### Step 2 -- 300 made-up farms and a KNN model
Now a bigger data set. Crop 1 is more likely on soil with higher pH and in warmer places, and a little more likely with more rain; random noise stands in for everything we did not measure. The ranges of the three features are very different.

```python
def make_farms(seed, n):
    """Made-up farms: crop 1 (rice) is more likely with higher pH, higher temperature and more rain."""
    rng = np.random.default_rng(seed)
    ph = rng.uniform(4.5, 8.5, n)
    temp = rng.uniform(15, 35, n)
    rain = rng.uniform(200, 1400, n)
    score = 1.2 * (ph - 6.5) + 0.35 * (temp - 25) + 0.002 * (rain - 800)
    crop = (score + rng.normal(0, 0.8, n) > 0).astype(int)
    return pd.DataFrame({"soil_ph": ph.round(2), "temperature_c": temp.round(1),
                         "rainfall_mm": rain.round(0), "crop": crop})

farm_data = make_farms(0, 300)
X = farm_data[["soil_ph", "temperature_c", "rainfall_mm"]]
y = farm_data["crop"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
print(X_train.agg(["min", "max"]).round(1))

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)
print("points stored by fit:", knn.n_samples_fit_)
```

```text
     soil_ph  temperature_c  rainfall_mm
min      4.5           15.1        200.0
max      8.5           35.0       1394.0
points stored by fit: 210
```

`fit` did not compute any formula: it stored the 210 training farms. Prediction is where the work happens: for each new farm the model measures the distance to all 210 stored farms. That also means KNN gets slower to predict as the stored data grows.

### Step 3 -- which feature decides the distance?
Take two farms from the training data and split their squared distance into the three features' contributions.

```python
a, b = X_train.iloc[0], X_train.iloc[1]
squared = (a - b) ** 2
print(squared.round(1))
print("share of the squared distance:")
print((squared / squared.sum()).round(4))
```

```text
soil_ph              7.8
temperature_c       17.6
rainfall_mm      50625.0
dtype: float64
share of the squared distance:
soil_ph          0.0002
temperature_c    0.0003
rainfall_mm      0.9995
dtype: float64
```

Rainfall supplies almost all of the distance, because its numbers are hundreds of times larger than the others. The pH difference, which matters a lot to a plant, is nearly invisible. The same thing happens in the bundled wine data. Here is the range of four of its 13 measurements:


```python
wine = load_wine()
wine_table = pd.DataFrame(wine.data, columns=wine.feature_names)
print(wine_table[["alcohol", "hue", "magnesium", "proline"]].agg(["min", "max"]))
```

```text
     alcohol   hue  magnesium  proline
min    11.03  0.48       70.0    278.0
max    14.83  1.71      162.0   1680.0
```

Proline is up to 1680 while hue is below 2. A distance on these raw numbers is mostly a distance in proline.

### Step 4 -- scaling inside a Pipeline
A **Pipeline** chains steps: here a `StandardScaler` and then the KNN model. When you call `fit` on the pipeline, the scaler learns its means and spreads from the **training** data only and the model is trained on the scaled training data. When you call `predict` or `score`, the same scaler (with the training means) is applied to the new data first. This keeps information from the test data out of the training (no *leakage*). Fitting a scaler on *all* the data before splitting would let the test data influence the scaling.

```python
unscaled = KNeighborsClassifier(n_neighbors=5).fit(X_train, y_train)
scaled = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)).fit(X_train, y_train)
print("accuracy without scaling:", round(unscaled.score(X_test, y_test), 3))
print("accuracy with scaling:   ", round(scaled.score(X_test, y_test), 3))
```

```text
accuracy without scaling: 0.6
accuracy with scaling:    0.911
```

On these 90 test farms, scaling lifts accuracy from 0.600 to 0.911. Without scaling, KNN is dominated by rainfall, which here is the weakest clue. With scaling every feature gets a fair say. Scaling does not always help this much, but for distance-based models it is the first thing to check.

### Step 5 -- the effect of k
Try several values of k with the scaled pipeline and compare the training and test accuracy. (Accuracy here is the share of correct predictions.)

```python
print("k    train acc   test acc")
for k in [1, 3, 5, 9, 15, 25, 51, 101]:
    model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k)).fit(X_train, y_train)
    print(f"{k:<4d} {model.score(X_train, y_train):9.3f} {model.score(X_test, y_test):10.3f}")
```

```text
k    train acc   test acc
1        1.000      0.900
3        0.952      0.889
5        0.952      0.911
9        0.948      0.900
15       0.948      0.900
25       0.948      0.878
51       0.938      0.878
101      0.924      0.833
```

With k = 1, training accuracy is a perfect 1.000: each training farm is its own nearest neighbour, so it "predicts" itself. That is memorising, and the test accuracy (0.900) is lower than for some larger k. For very large k (101 of 210 stored farms) both scores fall, because the vote is spread so wide it ignores local patterns: underfitting. A middle value works best here (k = 5 gives the highest test accuracy, 0.911), but with only 90 test farms the differences between neighbouring k values are small and partly luck. To choose k in a real project, use a validation set as in M04-L05, or cross-validation (M03-L06, and more in M05-L01); do not pick it by repeatedly looking at the test set.

### Step 6 -- an SVM street and the role of C
Two overlapping clouds of 30 points each. We fit a linear SVM with several values of C. For a linear SVM, the street is `2 / ||w||` wide, where `w` is the vector of coefficients (`coef_`); the support vectors are the points on or inside the street edges or on the wrong side (`n_support_` counts them per class).

```python
X_blobs, y_blobs = make_blobs(n_samples=60, centers=[[0, 0], [3, 3]], cluster_std=1.1, random_state=3)
print("C        support vectors   street width   training accuracy")
for C in [0.01, 0.1, 1, 100]:
    svm = SVC(kernel="linear", C=C).fit(X_blobs, y_blobs)
    width = 2 / np.linalg.norm(svm.coef_[0])
    print(f"{C:<8g} {svm.n_support_.sum():15d} {width:14.2f} {svm.score(X_blobs, y_blobs):18.3f}")
```

```text
C        support vectors   street width   training accuracy
0.01                  30           4.84              0.950
0.1                   13           2.48              0.983
1                      7           1.65              0.983
100                    5           1.30              0.983
```

Small C (0.01) gives a wide street (4.84 units) and half of all points (30 of 60) end up as support vectors, because many points sit inside the wide street. Large C (100) gives a narrow street (1.30) and only 5 support vectors: the line hugs the points. Accuracy on these training points is similar for C = 0.1 and larger. Which C is best for new data is again a question for validation.

The plot draws the data, the line, and the two street edges. Round markers are one class and squares the other; support vectors are circled.

```python
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
for ax, C in zip(axes, [0.01, 100]):
    svm = SVC(kernel="linear", C=C).fit(X_blobs, y_blobs)
    ax.scatter(*X_blobs[y_blobs == 0].T, marker="o", color="white", edgecolor="black", label="class 0")
    ax.scatter(*X_blobs[y_blobs == 1].T, marker="s", color="grey", edgecolor="black", label="class 1")
    ax.scatter(*svm.support_vectors_.T, s=200, facecolors="none", edgecolors="black", linewidths=2, label="support vectors")
    xs = np.linspace(-3, 6, 50)
    w, b = svm.coef_[0], svm.intercept_[0]
    for offset, style in [(0, "-"), (1, "--"), (-1, "--")]:
        ax.plot(xs, (offset - b - w[0] * xs) / w[1], "k" + style, linewidth=1.5)
    ax.set_xlim(-3, 6); ax.set_ylim(-3, 6)
    ax.set_title(f"linear SVM, C = {C:g}")
axes[0].legend(loc="upper left", fontsize=8)
plt.show()
```

Solid line: the boundary. Dashed lines: the street edges. The left panel (C = 0.01) has the wider street with many circled points; the right panel (C = 100) has the narrow street with few circled points.

### Step 7 -- curved data: linear against RBF
Now one class forms a ring around the other (`make_circles`). We split the points, scale them in a Pipeline and compare the two kernels.

```python
X_c, y_c = make_circles(n_samples=300, factor=0.4, noise=0.2, random_state=1)
Xc_train, Xc_test, yc_train, yc_test = train_test_split(X_c, y_c, test_size=0.3, random_state=0, stratify=y_c)
circle_models = {}
for kernel in ["linear", "rbf"]:
    circle_models[kernel] = make_pipeline(StandardScaler(), SVC(kernel=kernel)).fit(Xc_train, yc_train)
    print(f"{kernel:6s} train {circle_models[kernel].score(Xc_train, yc_train):.3f}   test {circle_models[kernel].score(Xc_test, yc_test):.3f}")
```

```text
linear train 0.595   test 0.567
rbf    train 0.929   test 0.956
```

The linear kernel is close to a coin toss (test accuracy 0.567): no straight line separates a ring from the points inside it. The RBF kernel bends the boundary around the inner group and scores far higher (0.956). The picture below shades the region each model assigns to each class (coarse grid; the lesson page describes it in words).


```python
xx, yy = np.meshgrid(np.linspace(-1.8, 1.8, 90), np.linspace(-1.8, 1.8, 90))
grid = np.c_[xx.ravel(), yy.ravel()]
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
for ax, kernel in zip(axes, ["linear", "rbf"]):
    zone = circle_models[kernel].predict(grid).reshape(xx.shape)
    ax.contourf(xx, yy, zone, levels=[-0.5, 0.5, 1.5], colors=["#ffffff", "#c8c8c8"])
    ax.scatter(*Xc_test[yc_test == 0].T, marker="o", color="white", edgecolor="black")
    ax.scatter(*Xc_test[yc_test == 1].T, marker="s", color="grey", edgecolor="black")
    ax.set_title(f"{kernel} kernel: test accuracy {circle_models[kernel].score(Xc_test, yc_test):.2f}")
plt.show()
```

Left panel: the linear boundary is a straight cut across the plane. Right panel: the RBF boundary is a closed curve around the inner group. In both panels white shows where the model predicts class 0 and light grey where it predicts class 1; test points are drawn as circles (class 0) and squares (class 1).

## Exercises
Do these in the notebook (option 3 above): the exercises need the libraries, so they do not run in the in-browser runner. Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, or it stopped with an error before it finished. When your answer is right, the check prints `Correct!`.

### Warm-up

**Three nearest neighbours by hand.** Five labelled points are given in two features, with a query point. Use NumPy to create:

- `dists`: the Euclidean distance from the query to each of the five points (an array of 5 numbers)
- `knn_label`: the label ("A" or "B") that the 3 nearest neighbours vote for (the majority among the 3 closest points)

Use the variables `points`, `labels` and `query`; do not type the distances or the label yourself. Think first: how will you turn the distances into "the three closest"?

### Practice

**Scaled and unscaled KNN on wine.** The starter loads the bundled wine data (178 wines, 13 chemical measurements, 3 cultivars) and splits it with `test_size=0.3`, `random_state=0` and `stratify=y`. Create:

- `unscaled_model`: a fitted `KNeighborsClassifier` with 5 neighbours, trained on the training part without any scaling
- `scaled_model`: a fitted **Pipeline** with a `StandardScaler` followed by a `KNeighborsClassifier` with 5 neighbours, trained on the training part
- `acc_unscaled` and `acc_scaled`: the accuracy of each on the **test** part

Think first: which of the 13 measurements will dominate the unscaled distance? Use the models to get the numbers; do not type them.

### Challenge

**Linear and RBF SVMs on half-moons, and the effect of C.** Customer behaviour forms two interleaving half-moons (`make_moons`), which no straight line can separate. The starter generates 300 points and splits them (`test_size=0.3`, `random_state=0`, `stratify=y`). Build three **Pipelines**, each a `StandardScaler` followed by an `SVC`:

- `"linear"`: `SVC(kernel="linear")`
- `"rbf"`: `SVC(kernel="rbf")`
- `"rbf_small_c"`: `SVC(kernel="rbf", C=0.01)`

Fit each on the training part and store, in dictionaries with those three keys, `acc` (accuracy on the test part) and `n_sv` (the **total** number of support vectors of the fitted SVC: sum the counts for both classes). Then set `best` to the key with the highest test accuracy.

Think first: where do you find the SVC inside a pipeline, and which attribute lists the number of support vectors per class? Use the models; do not type numbers.

## Common mistakes

### Skipping scaling for KNN or SVM
**What happens:** accuracy is much lower than it should be, and changing the units of one feature changes the predictions. **Why:** the feature with the biggest numbers dominates the distance (Step 3: rainfall supplied almost all of it). **Fix:** put a `StandardScaler` in a Pipeline in front of any distance-based model.

### Thinking KNN learns a formula
**What happens:** you expect `fit` to take long, or expect to read weights from the model. **Why:** KNN stores the training data (Step 2) and does the work at prediction time, comparing each new point with all stored ones. **Fix:** remember that prediction cost grows with the stored data, and that a KNN model has no coefficients to read.

### Choosing k = 1 because training accuracy is perfect
**What happens:** k = 1 scores 1.000 on the training data and looks ideal. **Why:** every training point is its own nearest neighbour, so it just predicts itself (Step 5). **Fix:** judge k on data the model has not stored (a validation set), and remember that a very large k underfits.

### Expecting a linear-kernel SVM to draw a curved boundary
**What happens:** the model scores near chance on ring-shaped or moon-shaped classes. **Why:** with a linear kernel the boundary is a straight line (or flat plane) in the original features (Step 7). **Fix:** try the RBF kernel on curved data; and remember that a more flexible kernel also needs checking for overfitting.

### Fitting the scaler on all the data before splitting
**What happens:** your test score is slightly too optimistic and you do not know why. **Why:** the scaler used the test rows to compute its means and spreads, which leaks information about the test set into training. **Fix:** split first, and fit the scaler on the training part only; a Pipeline does this for you automatically (Step 4).

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Five neighbours of a new point are listed with their distance and colour. What does this code print for a 3-nearest-neighbours vote?

```python
distance = [0.5, 2.0, 0.9, 1.4, 3.0]
colour = ["red", "blue", "blue", "red", "blue"]
nearest = sorted(zip(distance, colour))[:3]
votes = [c for d, c in nearest]
print(max(set(votes), key=votes.count))
```

<details><summary>Show answer</summary>

**Answer:** `red`

Sorted by distance, the three nearest are 0.5 (red), 0.9 (blue) and 1.4 (red). Red gets 2 votes and blue 1, so the prediction is red. Notice that blue wins if you count all five (3 against 2): only the k nearest take part.

</details>

**Question 2.** What does `fit` do for a KNeighborsClassifier?

- **A.** It stores the training points; the distance calculations happen when it predicts
- **B.** It learns a weight for each feature
- **C.** It searches for the best value of k
- **D.** It scales the features to the range 0 to 1

<details><summary>Show answer</summary>

**Answer:** A. It stores the training points; the distance calculations happen when it predicts

KNN is a 'lazy' learner: fit keeps the labelled points, and each prediction measures the distance from the new point to the stored ones. It learns no weights, does not choose k (you set it) and does not scale anything unless a scaler is in a Pipeline.

</details>

**Question 3.** Customers are described by annual income in rupees (values like 250,000 to 2,000,000) and age in years (20 to 70). Which feature dominates an unscaled Euclidean distance, and what should you do?

- **A.** Age, because it has the smaller numbers; leave it as it is
- **B.** Income, because its numbers are far larger; scale both features, for example with a StandardScaler inside a Pipeline
- **C.** Neither: Euclidean distance ignores units
- **D.** Income, but only if the two customers have different ages

<details><summary>Show answer</summary>

**Answer:** B. Income, because its numbers are far larger; scale both features, for example with a StandardScaler inside a Pipeline

A difference of 100,000 rupees in income is a huge number next to a 10-year difference in age, so income decides almost every distance. Standardising both features gives each a comparable spread, and doing it inside a Pipeline keeps the test data out of the scaler.

</details>

**Question 4.** You change a linear SVM from C = 100 to C = 0.01. What usually happens to the margin (the width of the street)?

- **A.** It becomes narrower, because the model is stricter
- **B.** It becomes wider, because the model tolerates more points inside the street or on the wrong side
- **C.** It does not change: C only changes the kernel
- **D.** It becomes zero

<details><summary>Show answer</summary>

**Answer:** B. It becomes wider, because the model tolerates more points inside the street or on the wrong side

A small C punishes training mistakes only lightly, so the SVM prefers a wide street even if a few points fall inside it or on the wrong side. A large C punishes mistakes heavily, giving a narrow street that hugs the training points.

</details>

**Question 5.** True or false: an SVM with a linear kernel can draw a curved (ring-shaped) boundary in the original features.

<details><summary>Show answer</summary>

**Answer:** False

A linear kernel gives a straight line (a flat plane in more features). To separate a ring of points from the points inside it you need a curved boundary, which the RBF kernel can provide.

</details>

## Go deeper
- [scikit-learn User Guide 1.6: Nearest Neighbors](https://scikit-learn.org/stable/modules/neighbors.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. Start with the section on nearest neighbours classification, which matches this lesson. The page also covers fast neighbour search structures and other uses of neighbours, which you can skip for now.
- [scikit-learn User Guide 1.4: Support Vector Machines](https://scikit-learn.org/stable/modules/svm.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. The classification section explains SVC, kernels and the C and gamma settings. The mathematical formulation further down is optional and uses optimisation notation.
- [scikit-learn example: Classifier comparison](https://scikit-learn.org/stable/auto_examples/classification/plot_classifier_comparison.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. A gallery of decision boundaries from many classifiers (including KNN, linear and RBF SVMs) on three small point clouds. Good for seeing what the shapes look like; the code is a long loop, so read it for the pictures.
- Data credit: the Wine recognition data (scikit-learn `load_wine`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).
