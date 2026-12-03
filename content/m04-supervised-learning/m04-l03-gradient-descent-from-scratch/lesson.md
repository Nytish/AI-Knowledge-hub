---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M04-L03"
title: "Gradient descent from scratch"
module: "M04"
objectives:
  - "You will be able to explain a gradient descent step as 'move each parameter a small step against the slope of the loss' and compute one update by hand."
  - "You will be able to implement batch gradient descent for linear regression with MSE in numpy and reach the least-squares solution within a stated tolerance."
  - "You will be able to diagnose a learning rate that is too small, about right or too large from the loss history, and explain why scaled features make gradient descent behave better."
duration_minutes: 90
difficulty: intermediate
prerequisites: ["M04-L02", "M00-L05"]
outcomes: ["OUT-M04-05"]
context_example: {region: india, description: "Learning the flat-price model from M04-L02 (area and bedrooms, standardised) by walking downhill on the MSE loss instead of calling LinearRegression."}
resources: ["RES-SKLEARN-SGD", "RES-NUMPY-BROADCASTING", "RES-NUMPY-DOCS"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Gradient descent from scratch

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m04-supervised-learning/m04-l03-gradient-descent-from-scratch/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 90 minutes (less if you only read). Prerequisites: M04-L02 (MSE) and M00-L05 (slopes and derivatives). Recommended first: M03-L04 (scaling), M00-L03 (vectors and matrices).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser.** The in-browser Python runner is available for lessons that use only standard Python. This lesson needs libraries (NumPy and matplotlib), so the runner is **not available** here: use option 3.
3. **Run the full notebook (needed to do the exercises).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python with NumPy and matplotlib installed).

Reading works on a phone. Running and typing the exercises is easier on a laptop or desktop computer.

### How a notebook works
A notebook is a page made of *cells*. A *code cell* contains Python code. To run it, click inside it and press *Shift + Enter* (or the Run button next to it). The result appears in the *output area* directly below the cell. Run the cells in order, from top to bottom, because later cells use names created in earlier ones. If things get confusing, restart and run everything again from the top: in Colab use the *Runtime* menu; in Jupyter (free notebook software you install on your own computer) use the *Kernel* menu.

## Learning goals
By the end of this lesson:
1. You will be able to explain a gradient descent step as 'move each parameter a small step against the slope of the loss' and compute one update by hand.
2. You will be able to implement batch gradient descent for linear regression with MSE in numpy and reach the least-squares solution within a stated tolerance.
3. You will be able to diagnose a learning rate that is too small, about right or too large from the loss history, and explain why scaled features make gradient descent behave better.

## Why it matters
In M04-L01 and M04-L02, `LinearRegression().fit(...)` produced the best line instantly. How could a computer find those numbers by itself? Most models, including logistic regression (M04-L04), boosted trees (M05-L03) and neural networks (M05B), have no instant formula. They are trained by **trial and improvement**: guess some numbers, measure the loss, nudge the numbers so the loss gets smaller, repeat. The most common way of nudging is **gradient descent**, and this lesson builds it from scratch in NumPy so that the training of any later model is no longer a black box.

## Intuition first
Imagine you are standing on a foggy hillside and want to reach the valley floor. You cannot see the valley, but you can feel the slope under your feet. A sensible plan: take a small step in the direction that goes downhill, feel the slope again, step again. Steep ground means you can take a bigger step; as the ground flattens you are near the bottom and your steps shrink. The *length* of each step is the **learning rate**: too short and the walk takes forever, too long and you may jump clear across the valley and land higher up on the other side.

For a model, the "hill" is the loss (the MSE of M04-L02) plotted against the model's numbers, and the "position" is the values of those numbers (the weights and the bias). The slope you feel is the **gradient**, from M00-L05: for each number, how fast the loss changes if you nudge that number. Gradient descent is exactly the fog-walk: compute the slopes, step every number against its slope, repeat. (Equally, picture tuning an oven knob: each bake tells you whether to turn it up or down, and roughly by how much.)

![A bowl-shaped loss curve with four numbered circles stepping down its left side towards the minimum, each step shorter than the last.](downhill-steps.svg)

**Text description of the diagram.** A bowl-shaped curve, with the parameter w on the horizontal axis and the loss on the vertical axis. Four round markers numbered 0 to 3 lie on the left slope of the bowl, each one lower and closer to the bottom than the previous one, joined by short dashed arrows pointing right and downwards. The arrows get shorter as the slope flattens. The lowest point of the bowl is marked "minimum: slope is 0". A note says: new w = old w - step size x slope; steep slope means a big step, flat slope means a small step.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed; the data is made up by code with a fixed seed, so you get exactly these numbers. The worked example uses a different set of flats from the exercises.

### Setup (first notebook cell)
The notebook's first cell loads the libraries and defines the helper that makes the made-up flats. Readers of this page need it to follow the steps below:

```python
import numpy as np
import matplotlib.pyplot as plt

def make_flats(seed, n, base, per_sqft, per_bedroom, noise, bed_noise):
    """Made-up flats. Bigger flats tend to have more bedrooms. price = base + per_sqft*area + per_bedroom*bedrooms + noise."""
    rng = np.random.default_rng(seed)
    area = rng.uniform(400, 1800, n)
    bedrooms = np.clip(np.round(area / 450 + rng.normal(0, bed_noise, n)), 1, 4)
    price = base + per_sqft * area + per_bedroom * bedrooms + rng.normal(0, noise, n)
    return area, bedrooms, price
```

### Step 1 -- one parameter, one valley
Start with the smallest possible case: one parameter `w` and a made-up loss with its lowest point at `w = 5`: `f(w) = (w - 5)**2 + 2`. The **slope** of this curve at a point (M00-L05) tells us which way is uphill and how steeply. You can estimate a slope without any calculus: nudge `w` a tiny bit each way and see how much `f` changes. This is the *finite-difference* check.

```python
def f(w):
    return (w - 5) ** 2 + 2

def slope(w):
    return 2 * (w - 5)          # the slope of f; check it by nudging below (M00-L05)

w = 1.0
h = 1e-6
numeric = (f(w + h) - f(w - h)) / (2 * h)
print("slope at w=1, by formula:        ", slope(w))
print("slope at w=1, by nudging w a bit:", round(numeric, 6))
```

```text
slope at w=1, by formula:         -8.0
slope at w=1, by nudging w a bit: -8.0
```

M00-L05 found slopes by nudging. A rule worth remembering: the slope of (w - a)**2 is 2 * (w - a); the nudging check above agrees.

### Step 2 -- step against the slope
At `w = 1` the slope is negative: moving right (bigger w) goes *down*. At a point where the slope is positive, moving left goes down. Either way, the downhill direction is *opposite to the sign of the slope*. So the update rule is: **new w = old w - learning rate x slope**. The **learning rate** is the step-size knob. Steep slope means a big step, flat slope means a small step, and at the bottom the slope is 0 so we stop moving. Here are six steps with a learning rate of 0.3.

```python
w = 1.0
lr = 0.3
for step in range(6):
    print(f"step {step}: w = {w:.4f}   loss = {f(w):.4f}   slope = {slope(w):.4f}")
    w = w - lr * slope(w)
```

```text
step 0: w = 1.0000   loss = 18.0000   slope = -8.0000
step 1: w = 3.4000   loss = 4.5600   slope = -3.2000
step 2: w = 4.3600   loss = 2.4096   slope = -1.2800
step 3: w = 4.7440   loss = 2.0655   slope = -0.5120
step 4: w = 4.8976   loss = 2.0105   slope = -0.2048
step 5: w = 4.9590   loss = 2.0017   slope = -0.0819
```

The loss falls at every step and the steps shrink as the slope flattens. `w` heads for 5, the bottom of the valley. The same idea in the diagram: each numbered circle is one position, and each arrow is one step.

### Step 3 -- one update by hand with two flats
Now a real model. Predict the price from a (standardised) area `x` with `prediction = w * x + b`, where `b` is the **bias** (what you predict when `x` is 0, the intercept of M04-L01). The loss is the MSE from M04-L02: the average of (prediction - price) squared. Each parameter has its own slope of the loss, and the **gradient** is just the list of these slopes: one per parameter. For the MSE, the slopes work out as

- slope for `w`: 2 x the average of (error x x)
- slope for `b`: 2 x the average of error

where error = prediction - price (the factor 2 comes from squaring; it is not dropped). We take these two formulas as given (they follow from the same rule); you can check them with the nudging trick of Step 1. Try it by hand on two flats with standardised areas -1 and +1 and prices 50 and 70 lakh, starting at `w = 0`, `b = 0`, with learning rate 0.1.

```python
x = np.array([-1.0, 1.0])
y = np.array([50.0, 70.0])
w, b, lr = 0.0, 0.0, 0.1

error = (w * x + b) - y                  # prediction minus price
grad_w = 2 * np.mean(error * x)
grad_b = 2 * np.mean(error)
print("errors:", error, " grad_w:", grad_w, " grad_b:", grad_b)

w = w - lr * grad_w
b = b - lr * grad_b
print("after one step: w =", w, " b =", b)
```

```text
errors: [-50. -70.]  grad_w: -20.0  grad_b: -120.0
after one step: w = 2.0  b = 12.0
```

Both slopes are negative (we predict too low), so both parameters go up: `w` to 2.0 and `b` to 12.0. Both were updated **from the same errors, computed before either changed**.

### Step 4 -- the data: made-up flats, standardised
Gradient descent works best when features have a similar size, so we standardise: subtract the average and divide by the spread (M03-L04). After that, the area has an average of 0 and a spread of 1. We also keep the unscaled version for later.

```python
area, bedrooms, price = make_flats(seed=7, n=100, base=12, per_sqft=0.055, per_bedroom=0, noise=9, bed_noise=0.8)   # 100 flats; we use only the area here
x = (area - area.mean()) / area.std()
y = price
print(f"standardised area: mean = {x.mean():.3f}, spread = {x.std():.3f}")
print(f"price: average = {y.mean():.1f} lakh")
```

```text
standardised area: mean = -0.000, spread = 1.000
price: average = 70.2 lakh
```

There is no test set in this lesson: we only study how training reaches the bottom of the bowl. In a real project you would compute the mean and spread on the training part only (M03-L05).

### Step 5 -- the training loop
Put Steps 2 and 3 in a loop: compute the errors, compute both slopes, update both parameters, record the loss. We start from `w = 0` and `b = 0`, so there is no randomness. The reference answer comes from `np.linalg.lstsq`, which solves least squares directly (the way `LinearRegression` does).

```python
def run_gd(x, y, lr, n_iters):
    w, b = 0.0, 0.0
    history = [np.mean((w * x + b - y) ** 2)]
    for _ in range(n_iters):
        error = (w * x + b) - y
        grad_w = 2 * np.mean(error * x)
        grad_b = 2 * np.mean(error)
        w = w - lr * grad_w
        b = b - lr * grad_b
        history.append(np.mean((w * x + b - y) ** 2))
    return w, b, np.array(history)

w_gd, b_gd, hist = run_gd(x, y, lr=0.2, n_iters=60)
A = np.column_stack([x, np.ones(len(x))])
w_ls, b_ls = np.linalg.lstsq(A, y, rcond=None)[0]
print(f"gradient descent: w = {w_gd:.4f}, b = {b_gd:.4f}")
print(f"least squares:    w = {w_ls:.4f}, b = {b_ls:.4f}")
print("loss at steps 0, 1, 5, 20, 60:", np.round(hist[[0, 1, 5, 20, 60]], 1))
```

```text
gradient descent: w = 21.5503, b = 70.2053
least squares:    w = 21.5503, b = 70.2053
loss at steps 0, 1, 5, 20, 60: [5478.3 2026.6  117.7   85.1   85.1]
```

Gradient descent and least squares arrive at the **same** answer: for linear regression the loss is a single smooth bowl, so there is only one bottom to find. Gradient descent is not a better method here, only a *different road* to the same place. The point is that the same loop trains models (logistic regression in M04-L04, and neural networks later) where no direct formula exists.

### Step 6 -- three learning rates
The learning rate is the one knob. Try one that is tiny, one that is about right and one that is too big, all for 60 steps. A learning rate is too big when each step overshoots the bottom by more than it started away.

```python
runs = {}
for lr in [0.002, 0.3, 1.1]:
    runs[lr] = run_gd(x, y, lr, 60)[2]
    print(f"lr = {lr:5}: first loss = {runs[lr][0]:10.1f}   final loss = {runs[lr][-1]:14.1f}")
print(f"best possible (least squares) loss = {np.mean((w_ls * x + b_ls - y) ** 2):.1f}")
# (the notebook also plots the three loss curves on a log scale)
```

```text
lr = 0.002: first loss =     5478.3   final loss =         3419.1
lr =   0.3: first loss =     5478.3   final loss =           85.1
lr =   1.1: first loss =     5478.3   final loss = 17123650687929.1
best possible (least squares) loss = 85.1
```

Read the three lines. The tiny rate (lr 0.002, dotted line in the notebook plot) barely moves: after 60 steps the loss is still far above the best possible. The middle rate (0.3, solid line) reaches the best possible loss. The big rate (1.1, dashed line) makes the loss **grow**: each step overshoots the bottom by more than the last, so the parameters blow up. A bigger learning rate is not always faster: past a limit it fails completely. In the log-scale plot a falling curve means learning, a flat one means "too slow" and a rising one means "diverging".

### Step 7 -- the sign error and the unscaled features
Two things that go wrong. First, stepping *with* the slope instead of against it (`w = w + lr * grad`): you walk uphill. Second, skipping the scaling: the raw area is around 1,000 while a good slope is tiny, so the bowl becomes a long, narrow valley and no single learning rate suits both directions.

```python
# 1) the sign error: step WITH the gradient
w_bad, b_bad = 0.0, 0.0
for _ in range(10):
    error = (w_bad * x + b_bad) - y
    w_bad = w_bad + 0.2 * 2 * np.mean(error * x)
    b_bad = b_bad + 0.2 * 2 * np.mean(error)
print(f"wrong sign: loss after 10 steps = {np.mean((w_bad * x + b_bad - y) ** 2):.0f}   (it started at {hist[0]:.0f})")

# 2) unscaled area (in square feet), same loop
with np.errstate(all="ignore"):
    for lr in [0.2, 1e-7]:
        w_raw, b_raw, hist_raw = run_gd(area, y, lr, 60)
        print(f"raw area, lr = {lr:g}: final loss = {hist_raw[-1]:.4g}")
```

```text
wrong sign: loss after 10 steps = 4512485   (it started at 5478)
raw area, lr = 0.2: final loss = nan
raw area, lr = 1e-07: final loss = 105.4
```

With the wrong sign the loss gets bigger, not smaller. On the raw area, the learning rate that worked before makes the loss explode (a final loss of `inf` or `nan` means the numbers overflowed), and a rate small enough to be safe still leaves the loss at 105.4 after the same 60 steps, against 85.1 with the scaled area (the bias barely moves when the steps are that small). After scaling, one rate suits all parameters. Scaling changes the *path* gradient descent takes, not the answer least squares finds: predictions from the unscaled and scaled models are the same once both are fully trained.

### Step 8 -- several features at once (words only)
With two features there is one weight per feature and one slope per weight: the slope for each weight is 2 x the average of (error x *that feature's column*), and the slope for the bias is 2 x the average of error. All slopes are computed from the *same* errors, and all parameters are updated together. Doing this one feature at a time with already-updated numbers is a common slip (see Common mistakes). That generalisation to several features is what you write yourself in the Practice. **Note:** real libraries use mini-batches (a small random handful of rows per step, called stochastic gradient descent, or SGD) so that huge tables can be trained quickly: see the scikit-learn page in Go deeper and M05B-L02. We use all rows at every step here ("batch" gradient descent).

```python
X_demo = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])     # 3 flats, 2 features
error_demo = np.array([1.0, 0.0, -1.0])                      # one error per flat
print("X_demo.T @ error_demo =", X_demo.T @ error_demo, " (one number per feature column)")
```

```text
X_demo.T @ error_demo = [-4. -4.]  (one number per feature column)
```

Matrix notation (M00-L03) does the per-column sums in one go: `X.T @ error` gives one sum for each feature column, here 1x1 + 3x0 + 5x(-1) = -4 and 2x1 + 4x0 + 6x(-1) = -4.

## Exercises
Do these in the notebook (option 3 above): the exercises need the libraries, so they do not run in the in-browser runner. Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: you have not run your own cell yet, or it stopped with an error before it finished. When your answer is right, the check prints `Correct!`.

### Warm-up
**One gradient descent step.** A loss is `f(w) = (w - 3)**2`. Write the function `grad(w)` that returns the slope of `f` at `w` (the rule is in Step 1), then do **one** step of gradient descent from `w0 = 0.0` with learning rate `lr = 0.1` and store the new value in `w_new`. Use `grad` and the variables; do not type the answers.

### Practice
**Write batch gradient descent.** The starter standardises the features of 200 made-up flats (area and bedrooms, which are correlated because bigger flats tend to have more bedrooms) into a table `X` with two columns and keeps the prices in `y`. Complete the function `gradient_descent(X, y, lr, n_iters)`:

- start from weights `w` of zeros (one per column) and `b = 0.0`
- repeat `n_iters` times: compute all errors with the current `w` and `b`; compute the slope for every weight and for the bias (the formulas are in Step 3 and Step 8); update **all** parameters together
- record the loss (MSE) before the first update and after each update, so `history` has `n_iters + 1` entries
- return `w`, `b` and the history as a NumPy array

The check runs your function for 200 iterations with `lr = 0.1` and compares it with `np.linalg.lstsq`; it also runs it on a second small table to make sure it is not hard-wired to this one.

### Challenge
**Diagnose three learning rates.** This exercise uses **your** `gradient_descent`, `X` and `y` from the Practice cell, so run Practice first (its check must print `Correct!`). The starter adds the best possible loss `ls_loss` from `np.linalg.lstsq`. Run the function for **200 iterations** with each learning rate in `learning_rates = [0.001, 0.1, 0.6]` and give each run a label from its loss history, using this rule:

- `'diverges'` if the final loss is **larger than the first loss**
- otherwise `'too small'` if the final loss is still **more than 10 times `ls_loss`**
- otherwise `'good'`

Store the three labels, in the order of the learning rates, in the list `labels`. Then, for the run with `lr = 0.1`, store in `n_close` the **first number of updates** after which the loss is within 1 per cent of `ls_loss` (loss <= 1.01 * `ls_loss`); the history entry at position k is the loss after k updates. Think first: what will `lr = 0.001` look like after 200 steps?

## Common mistakes

### Thinking a bigger learning rate is always faster
**What happens:** you raise the learning rate and the loss gets bigger or becomes `nan`. **Why:** past a limit each step overshoots the bottom by more than the last one (Step 6, rate 1.1). **Fix:** if the loss rises, divide the learning rate by 3 to 10 and try again.

### Stepping with the gradient instead of against it
**What happens:** the loss climbs at every step. **Why:** the gradient points uphill (Step 7). **Fix:** `w = w - lr * grad_w`, with the minus sign.

### Forgetting the bias, or updating one weight at a time with half-updated numbers
**What happens:** the predictions are off by a constant, or the result differs from least squares. **Why:** the bias has its own slope and needs its own update; and if you recompute the errors between updating the first and the second weight, the second slope is computed for different parameters from the first. **Fix:** compute the errors once per step, compute all slopes, then update everything.

### Expecting gradient descent to beat least squares
**What happens:** you hope for a lower loss than `LinearRegression` gives. **Why:** for linear regression the MSE has a single bowl, so every correct route ends at the same bottom (Step 5). **Fix:** use gradient descent for models without a direct formula; check your own code against `np.linalg.lstsq`.

### Skipping feature scaling
**What happens:** training is extremely slow or explodes. **Why:** features of very different sizes make the loss surface a long, narrow valley (Step 7). **Fix:** standardise the features first (M03-L04).

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
w = 2
grad = 4
lr = 0.25
w = w - lr * grad
print(w)
```

<details><summary>Show answer</summary>

**Answer:** `1.0`

The step is lr times grad = 0.25 x 4 = 1, and it is subtracted: 2 - 1 = 1. Because 0.25 is a float, Python prints 1.0.

</details>

**Question 2.** Why does the update rule have a minus sign: w = w - lr * grad?

- **A.** The gradient points uphill, and we want to go downhill, so we move against it
- **B.** Learning rates are always negative
- **C.** The minus keeps w from becoming negative
- **D.** It makes the loss larger so the model learns faster

<details><summary>Show answer</summary>

**Answer:** A. The gradient points uphill, and we want to go downhill, so we move against it

The slope (gradient) points in the direction in which the loss rises fastest. To lower the loss we step the opposite way, hence the minus sign. With a plus sign the loss would grow at every step.

</details>

**Question 3.** A training loop for linear regression has just updated the weight (`w = w - lr * grad_w`). Which line correctly updates the bias `b`, whose slope is stored in `grad_b`?

- **A.** b = b - lr * grad_b
- **B.** b = b + lr * grad_b
- **C.** b = b - grad_b
- **D.** b = lr * grad_b

<details><summary>Show answer</summary>

**Answer:** A. b = b - lr * grad_b

The bias is a parameter like any other: move it against its own slope, scaled by the learning rate. `+` walks uphill, dropping `lr` ignores the step size, and replacing b with the step throws away its current value.

</details>

**Question 4.** You print the loss every 20 steps and see: 8900, 9400, 21000, 160000, 1500000. What is the most likely cause?

- **A.** The learning rate is too large
- **B.** The learning rate is too small
- **C.** The model has converged
- **D.** The features are standardised

<details><summary>Show answer</summary>

**Answer:** A. The learning rate is too large

A loss that grows (and grows faster and faster) means each step overshoots the bottom by more than it started away: the learning rate is too large. A rate that is too small would show a loss that falls very slowly, and a converged model shows a flat curve at a low value. (The numbers here are illustrative.)

</details>

**Question 5.** True or false: scaling the features changes the predictions of the least-squares solution for linear regression.

<details><summary>Show answer</summary>

**Answer:** False

The best-fitting line (and so its predictions) is the same whether or not you rescale the inputs; only the coefficient values change. What scaling changes is the path of gradient descent: with similar-sized features the loss surface is a round bowl rather than a long narrow valley, so one learning rate works for all parameters.

</details>

## Go deeper
- [scikit-learn User Guide 1.5: Stochastic Gradient Descent](https://scikit-learn.org/stable/modules/sgd.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. How the library does what you coded, using one row or a small batch at a time, plus tips on feature scaling. It assumes you know the idea already and covers many options; read the introduction and the tips on practical use.
- [NumPy user guide: Broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html) -- NumPy developers; free public documentation, no account needed; BSD-3-Clause licence. Explains how NumPy combines arrays of different shapes, such as subtracting the column averages from a table in the standardising step. A short reference page rather than a tutorial.
- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) -- NumPy developers; free public documentation, no account needed; BSD-3-Clause licence. A gentle tour of arrays, `np.mean`, matrix products and other things used in this lesson. Good to skim if `X.T @ error` looked unfamiliar.
