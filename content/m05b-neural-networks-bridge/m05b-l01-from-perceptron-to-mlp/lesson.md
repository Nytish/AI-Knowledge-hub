---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M05B-L01"
title: "From perceptron to MLP"
module: "M05B"
objectives:
  - "You will be able to compute the output of a single artificial neuron by hand as a weighted sum plus bias passed through an activation (step, sigmoid or ReLU)."
  - "You will be able to show that one linear neuron cannot solve XOR and that a two-layer network with given weights can, by running its forward pass in numpy matrices."
  - "You will be able to train scikit-learn's MLPClassifier on curved data and explain hidden layers, activations and training by gradient descent with backpropagation in plain words."
duration_minutes: 80
difficulty: intermediate
prerequisites: ["M04-L03", "M00-L03"]
outcomes: ["OUT-M05B-01"]
context_example: {region: global, description: "XOR as a light switch puzzle: a corridor lamp with two switches is on when exactly one switch is up, which no single straight line can decide."}
resources: ["RES-SKLEARN-NEURAL-NETWORKS", "RES-NUMPY-DOCS"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# From perceptron to MLP

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m05b-neural-networks-bridge/m05b-l01-from-perceptron-to-mlp/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 80 minutes (less if you only read): about 5 for the hook, 15 for the intuition, 25 for the worked example, 25 for the exercises and 10 for the quiz. Prerequisites: M04-L03 (gradient descent from scratch) and M00-L03 (vectors and matrix products).*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produced. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser.** Not for this lesson. The in-browser runner is available for lessons that use only standard Python; this lesson needs libraries (numpy and scikit-learn), so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python with numpy, matplotlib and scikit-learn). It runs in a few seconds on a normal CPU and needs no GPU, no API key and no download.

Reading works on a phone. Running the exercises is easier on a laptop or desktop computer.

### How a notebook works
A notebook is a page made of *cells*. A *code cell* contains Python. Click inside it and press *Shift + Enter* to run it; the result appears directly below. Run the cells in order from top to bottom, because later cells use names created in earlier ones. If things get confusing, restart and run everything again from the top (*Runtime* menu in Colab, *Kernel* menu in Jupyter).

## Learning goals
By the end of this lesson:
1. You will be able to compute the output of a single artificial neuron by hand as a weighted sum plus bias passed through an activation (step, sigmoid or ReLU).
2. You will be able to show that one linear neuron cannot solve XOR and that a two-layer network with given weights can, by running its forward pass in numpy matrices.
3. You will be able to train scikit-learn's MLPClassifier on curved data and explain hidden layers, activations and training by gradient descent with backpropagation in plain words.

## Why it matters
A corridor has two light switches, one at each end. The lamp is on when *exactly one* switch is up: flip either switch and the lamp changes. Try to draw one straight line on paper that puts the "lamp on" cases on one side and the "lamp off" cases on the other. You will not succeed, and that small failure is the reason neural networks have layers.

Neural networks power image recognition, speech and the language models behind chatbots. All of them are built from the same small parts that you meet here: weighted sums, activations and layers, trained by the gradient descent you already know (M04-L03). This lesson opens a four-lesson bridge: next you will train a network in PyTorch (M05B-L02), then meet embeddings (L03) and attention (L04).

## Intuition first
A **neuron** is a tiny function: it takes some numbers, multiplies each by a **weight** (how much that input matters), adds the results, adds a **bias** (a constant that shifts the total) and passes the total through an **activation function**. Think of a weighted vote followed by a decision. An artificial neuron is not a model of a brain cell; it is just this arithmetic.

Three common activations turn the total `z` into an output:

| Activation | Rule | Shape |
|---|---|---|
| step | 1 if z is above 0, else 0 | a hard switch |
| sigmoid | 1 / (1 + e^(-z)) | a smooth S between 0 and 1 |
| ReLU | z if z is positive, else 0 | flat, then a straight rise |

With a step activation, one neuron says "1" on one side of a straight line and "0" on the other. That is enough for tasks such as "both inputs on" (AND) or "at least one on" (OR). It is not enough for XOR, because the two "on" cases sit on opposite corners of a square. The cure is a **hidden layer**: a row of neurons between the inputs and the output. Each hidden neuron draws its own line, and the output neuron combines the lines. A network like this is called a **multi-layer perceptron (MLP)**.

![A neuron with inputs x1 and x2, weights w1 and w2, a sum with bias b and an activation f giving the output; next to it a network with two inputs, a hidden layer of three neurons and one output neuron.](neuron-and-network.svg)

**Text description of the diagram.** Left: two circles `x1` and `x2` have arrows labelled `w1` and `w2` to a circle with a sum sign. A note says "+ bias b". An arrow leads to a box `f(z)` (the activation) and then to the output. Underneath: z = w1*x1 + w2*x2 + b, out = f(z). Right, behind a dashed divider: two input circles, each with an arrow to each of three hidden circles, and each hidden circle with an arrow to one output circle.

Two ideas to hold on to:

- **Layers need activations.** If you stack layers without an activation, the whole stack collapses into a single layer (the weight matrices multiply into one matrix). The bend of the activation is what makes depth useful.
- **Training is gradient descent.** A network *learns* its weights by measuring a **loss** (how wrong it is) and nudging all weights downhill, as in M04-L03. **Backpropagation** is the efficient way to compute the gradient for every weight in one backward sweep (it applies the chain rule from the output back to the input). It is not a second learning rule: backpropagation finds the gradients, gradient descent uses them.

## Worked example
The notebook contains the same steps. The output under each block is what Python really printed (numpy 2.5.5 and scikit-learn 1.9.1).

### Step 1 -- one neuron by hand
Should you carry an umbrella? Two inputs between 0 and 1: chance of rain (0.8) and windiness (0.3). Rain pushes towards yes (weight 2.0), wind pushes towards no (weight -1.0), and the bias -0.5 is a general reluctance.

```python
x = np.array([0.8, 0.3])      # chance of rain, windiness
w = np.array([2.0, -1.0])     # weights
b = -0.5                      # bias

z = np.dot(w, x) + b          # weighted sum plus bias
print('z =', round(z, 4))
print('step    :', 1 if z > 0 else 0)
print('sigmoid :', round(1 / (1 + np.exp(-z)), 4))
print('relu    :', round(float(np.maximum(0.0, z)), 4))
```

```text
z = 0.8
step    : 1
sigmoid : 0.69
relu    : 0.8
```

By hand: 2.0 x 0.8 = 1.6, then -1.0 x 0.3 = -0.3, then the bias -0.5: 1.6 - 0.3 - 0.5 = 0.8. Positive, so the step says yes; the sigmoid says "69 percent yes"; ReLU passes 0.8 through.

### Step 2 -- one neuron draws one straight line
We test every combination of two weights and a bias on a grid from -2 to 2 (step 0.25) for a step neuron, and keep the best number of correct rows out of 4. **AND** is 1 only when both inputs are 1, **OR** is 1 when at least one is, **XOR** ("exclusive or") is 1 when exactly one is: the corridor lamp.

```python
import itertools
inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
tasks = {'AND': [0, 0, 0, 1], 'OR': [0, 1, 1, 1], 'XOR': [0, 1, 1, 0]}
grid = np.arange(-2, 2.01, 0.25)

for name, target in tasks.items():
    best = 0
    for w1, w2, bias in itertools.product(grid, grid, grid):
        predicted = (inputs @ np.array([w1, w2]) + bias > 0).astype(int)
        best = max(best, int((predicted == np.array(target)).sum()))
    print(f'{name}: best single neuron gets {best} of 4 rows right')
```

```text
AND: best single neuron gets 4 of 4 rows right
OR: best single neuron gets 4 of 4 rows right
XOR: best single neuron gets 3 of 4 rows right
```

A grid search is not a proof, but the picture of the four corners is: no line separates XOR. The notebook also shows the historic **perceptron learning rule** (nudge the weights by `learning_rate * (target - prediction) * x` after each mistake) learning AND in ten passes: it ends with weights `[1. 0.5]` and bias `-1.0`.

### Step 3 -- stacking neurons: a forward pass with matrices
Computing the output from the input, layer by layer, is the **forward pass**. One layer is one matrix product: if `X` has shape (rows, inputs) and the weight matrix `W` has shape (inputs, units), then `X @ W + b` has shape (rows, units); each column of `W` holds one neuron's weights. Here is a 2-3-1 network with made-up weights on three rows at once:

```python
X_demo = np.array([[1.0, 2.0], [0.0, -1.0], [-2.0, 0.5]])     # 3 rows, 2 inputs
W1 = np.array([[1.0, -1.0, 0.5], [0.5, 1.0, -1.0]])           # (2 inputs, 3 hidden units)
b1 = np.array([0.0, 0.5, -0.5])
W2 = np.array([[1.0], [-0.5], [2.0]])                         # (3 hidden units, 1 output)
b2 = np.array([0.1])

hidden = np.maximum(0, X_demo @ W1 + b1)       # ReLU on the hidden layer
output = hidden @ W2 + b2                      # no activation on the output here
print('X', X_demo.shape, '-> hidden', hidden.shape, '-> output', output.shape)
print('hidden:')
print(hidden)
print('output:', output.ravel())
```

```text
X (3, 2) -> hidden (3, 3) -> output (3, 1)
hidden:
[[2.  1.5 0. ]
 [0.  0.  0.5]
 [0.  3.  0. ]]
output: [ 1.35  1.1  -1.4 ]
```

**Two linear layers are one.** Without an activation in between, `(X @ A) @ B` equals `X @ (A @ B)`:

```python
rng = np.random.default_rng(0)
A = rng.normal(size=(2, 4))
B = rng.normal(size=(4, 1))
X_rand = rng.normal(size=(5, 2))
print('same result:', np.allclose((X_rand @ A) @ B, X_rand @ (A @ B)))
print('combined matrix shape:', (A @ B).shape)
```

```text
same result: True
combined matrix shape: (2, 1)
```

### Step 4 -- training a network with scikit-learn
A layer with `n_in` inputs and `n_out` neurons has `n_in * n_out + n_out` parameters (weights plus biases). A 2-8-1 network has `2*8+8 = 24` in the first layer and `8*1+1 = 9` in the second: 33.

The data are two concentric rings (`make_circles`), which no straight line can separate. We compare logistic regression (one neuron with a sigmoid) with `MLPClassifier` (scikit-learn's MLP) with 8 hidden neurons. The accuracy is measured on 100 held-out test points.

```python
Xc, yc = make_circles(n_samples=400, noise=0.1, factor=0.4, random_state=1)
Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    Xc, yc, test_size=0.25, random_state=1, stratify=yc)

line_model = LogisticRegression().fit(Xc_train, yc_train)
net = MLPClassifier(hidden_layer_sizes=(8,), max_iter=2000, random_state=1).fit(Xc_train, yc_train)
print('one neuron (logistic regression) test accuracy:', round(line_model.score(Xc_test, yc_test), 3))
print('MLP with 8 hidden neurons test accuracy       :', round(net.score(Xc_test, yc_test), 3))
print('weight matrix shapes:', [c.shape for c in net.coefs_])
print('parameters by the formula n_in * n_out + n_out per layer:', 2 * 8 + 8 + 8 * 1 + 1, '| iterations used:', net.n_iter_)
```

```text
one neuron (logistic regression) test accuracy: 0.45
MLP with 8 hidden neurons test accuracy       : 1.0
weight matrix shapes: [(2, 8), (8, 1)]
parameters by the formula n_in * n_out + n_out per layer: 33 | iterations used: 1380
```

One neuron is no better than guessing here (0.45): its single line cannot follow a ring. The hidden layer fixes it. The loss, plotted in the notebook, fell from 0.79 at the first iteration to 0.062 at the last. Finally, scale your inputs: when we stretch the second column by 1000 and train the same network, the test accuracy drops from 1.0 (with `StandardScaler`) to 0.55 (without). These figures are from this run; other library versions may differ a little.

## Exercises
Do these in the notebook. Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. A `NameError` means Python does not know one of the names: run your own cell first, and make sure it did not stop with an error. When your answer is right, the check prints `Correct!`. These exercises need numpy and scikit-learn, so they run in the notebook (Colab or Jupyter), not in the website's browser runner.

### Warm-up
**Write a neuron function.** Write `neuron(x, w, b, activation)`. `x` and `w` are numpy arrays of the same length, `b` is a number and `activation` is the text `'step'`, `'sigmoid'` or `'relu'`. It returns the weighted sum plus bias, passed through the chosen activation. The step gives 1 when the sum is above 0 and 0 otherwise (so exactly 0 gives 0).

### Practice
**The XOR forward pass.** A two-layer network with given weights solves XOR: two hidden step neurons (the first fires for OR, the second for AND), and an output neuron that fires when OR is on and AND is off. The starter gives `X_xor` (4 rows, 2 inputs), the weights and a `step` function. Compute `hidden` (shape 4 x 2) and `outputs` with numpy matrix products from the given arrays; do not type the answers.

### Challenge
**A perceptron against an MLP on two half-moons.** On the data from `make_moons` (split for you), fit a `Perceptron(random_state=0)` and an `MLPClassifier` with two hidden layers of 32 neurons, `random_state=0` and enough iterations to converge. Store the two test accuracies in `perc_acc` and `mlp_acc`, and the total number of parameters of the MLP in `n_params`, counted from the fitted model's `coefs_` and `intercepts_` (do not type the number). The check requires the MLP to reach at least 0.95 and to beat the perceptron by at least 0.1.

## Common mistakes

### Thinking a neuron works like a brain cell
**What happens:** the word "neuron" suggests something mysterious. **Why:** the name is historical; an artificial neuron is only a weighted sum plus a bias, passed through a squashing function. **Fix:** when in doubt, write the neuron out as `np.dot(w, x) + b` followed by the activation.

### Stacking layers without an activation
**What happens:** a "deep" network does no better than a straight line. **Why:** two linear layers are one linear layer, because the matrices multiply into one (Step 3). **Fix:** put an activation such as ReLU between layers.

### Expecting more layers to always help
**What happens:** a bigger network fits the training points perfectly but does worse on new points. **Why:** more parameters can memorise noise (overfitting), especially with small data. **Fix:** compare train and test accuracy, and start small.

### Treating backpropagation as a different learning rule
**What happens:** learners ask whether to use "backpropagation or gradient descent". **Why:** they do different jobs. **Fix:** remember the split: backpropagation computes the gradients of the loss for all weights; gradient descent (M04-L03) moves the weights using them.

### Forgetting to scale the inputs
**What happens:** training is slow or the accuracy is poor (Step 4: 0.55 instead of 1.0). **Why:** one huge input column dominates the weighted sums and the gradients. **Fix:** rescale the columns, for example with `StandardScaler`, before training.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
import numpy as np
print(np.maximum(0.0, 2 * 1.0 + (-1) * 3.0 + 0.5))
```

<details><summary>Show answer</summary>

**Answer:** `0.0`

The weighted sum plus bias is 2 - 3 + 0.5 = -0.5, which is negative, and ReLU turns negative values into 0 (here written with np.maximum(0.0, ...)).

</details>

**Question 2.** What does the bias of a neuron do?

- **A.** It scales every input by the same factor.
- **B.** It is the output of the neuron.
- **C.** It shifts the weighted sum up or down before the activation, moving where the neuron switches on.
- **D.** It chooses which activation function is used.

<details><summary>Show answer</summary>

**Answer:** C. It shifts the weighted sum up or down before the activation, moving where the neuron switches on.

The bias is a constant added to the weighted sum. A larger bias makes the neuron switch on more easily; a negative one makes it more reluctant. The weights scale the inputs; the output is what comes out of the activation; the activation is chosen by the designer.

</details>

**Question 3.** Why can a single step neuron not solve XOR?

- **A.** It has too few inputs.
- **B.** XOR needs a learning rate.
- **C.** Step activations are not allowed in networks.
- **D.** Its decision boundary is a straight line, and no straight line separates the on corners from the off corners.

<details><summary>Show answer</summary>

**Answer:** D. Its decision boundary is a straight line, and no straight line separates the on corners from the off corners.

A single neuron splits the plane with one straight line. For XOR the two on points are on opposite corners of a square, so any line that puts them together also catches an off corner. A hidden layer fixes this by combining several lines.

</details>

**Question 4.** Two linear layers are stacked with no activation between them. What is the result equivalent to?

- **A.** A single linear layer: the two weight matrices multiply into one matrix.
- **B.** A network with a ReLU in the middle.
- **C.** A network that can solve XOR.
- **D.** A layer with twice as many inputs.

<details><summary>Show answer</summary>

**Answer:** A. A single linear layer: the two weight matrices multiply into one matrix.

(X @ W1) @ W2 equals X @ (W1 @ W2): one linear map. Depth only helps when an activation bends the signal between layers.

</details>

**Question 5.** Which statement about backpropagation and gradient descent is right?

- **A.** They are two competing learning rules.
- **B.** Gradient descent computes the gradients, and backpropagation updates the biases.
- **C.** Backpropagation is only used for step activations.
- **D.** Backpropagation computes the gradients of the loss for all weights efficiently, and gradient descent uses them to update the weights.

<details><summary>Show answer</summary>

**Answer:** D. Backpropagation computes the gradients of the loss for all weights efficiently, and gradient descent uses them to update the weights.

Backpropagation is the chain rule applied from the output back to the input to get all gradients in one sweep. Gradient descent (M04-L03) takes those gradients and steps the weights downhill. They work together.

</details>


## Go deeper
- [scikit-learn User Guide: Neural network models (supervised)](https://scikit-learn.org/stable/modules/neural_networks_supervised.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause licence. The reference for `MLPClassifier`, with the maths of the forward pass, loss and backpropagation written out. It is more formal than this lesson.
- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) -- NumPy developers; free public documentation, no account needed; BSD-3-Clause licence. Arrays, shapes and matrix products, if the `@` and shape lines above felt quick.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
