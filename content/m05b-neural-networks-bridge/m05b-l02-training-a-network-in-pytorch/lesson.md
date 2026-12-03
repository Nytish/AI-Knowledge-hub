---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M05B-L02"
title: "Training a network in PyTorch"
module: "M05B"
objectives:
  - "You will be able to turn numpy data into PyTorch tensors with the right dtype and define a small MLP with nn.Sequential, stating its number of parameters."
  - "You will be able to write a mini-batch training loop (forward pass, cross-entropy loss, zero_grad, backward, optimiser step) with a fixed seed."
  - "You will be able to evaluate the trained network on held-out data in eval mode under torch.no_grad and reach at least 0.90 test accuracy on the 8x8 digits."
duration_minutes: 90
difficulty: advanced
prerequisites: ["M05B-L01"]
outcomes: ["OUT-M05B-02"]
context_example: {region: global, description: "Reading handwritten digits (0-9) from tiny 8x8 images, the classic first network task, here in a CPU-friendly size (bundled digits data)."}
resources: ["RES-PYTORCH-TUTORIALS", "RES-PYTORCH-BUILD-MODEL", "RES-PYTORCH-OPTIMIZATION"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Training a network in PyTorch

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m05b-neural-networks-bridge/m05b-l02-training-a-network-in-pytorch/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 90 minutes (less if you only read): about 5 for the hook, 15 for the intuition, 35 for the worked example, 10 for the formal details and 25 for the exercises and quiz. Prerequisites: M05B-L01 (neurons, layers, backpropagation in words); it builds on gradient descent from M04-L03.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produced. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser.** Not for this lesson. The in-browser runner is available for lessons that use only standard Python; this lesson needs libraries (PyTorch, numpy, scikit-learn), so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account; PyTorch is already installed there), or download it and run it in Jupyter on your own computer (needs Python with torch, numpy, matplotlib and scikit-learn; the smaller CPU build of PyTorch is enough). It runs in about ten seconds on a normal CPU. No GPU, API key or download is needed.

Reading works on a phone. Running the exercises is easier on a laptop or desktop computer.

### How a notebook works
A notebook is a page made of *cells*. A *code cell* contains Python. Click inside it and press *Shift + Enter* to run it; the result appears directly below. Run the cells in order from top to bottom, because later cells use names created in earlier ones. If things get confusing, restart and run everything again from the top (*Runtime* menu in Colab, *Kernel* menu in Jupyter).

## Learning goals
By the end of this lesson:
1. You will be able to turn numpy data into PyTorch tensors with the right dtype and define a small MLP with nn.Sequential, stating its number of parameters.
2. You will be able to write a mini-batch training loop (forward pass, cross-entropy loss, zero_grad, backward, optimiser step) with a fixed seed.
3. You will be able to evaluate the trained network on held-out data in eval mode under torch.no_grad and reach at least 0.90 test accuracy on the 8x8 digits.

## Why it matters
Banks, post offices and exam boards have long needed machines that read handwritten digits. The task is the classic first job for a neural network: the input is a small picture, the output is one of ten labels. In M05B-L01, `MLPClassifier` trained such networks in one line and hid the loop. PyTorch is the library used for most modern deep learning, and it shows every step. Once you can read and write this loop, you can read the training code of almost any deep-learning project, because the same five lines train a digit reader and a language model alike. (The same idea also reads handwritten amounts on paper forms or postal codes; here we use the small bundled digits data.)

## Intuition first
Training is a cycle with five steps that repeat for every small group of images (a **mini-batch**):

1. clear the old gradients,
2. run the images through the network (**forward pass**) to get scores,
3. measure how wrong the scores are with a **loss**,
4. work backwards to find how each weight contributed to the loss (**backward pass**, which is backpropagation from M05B-L01),
5. move every weight a small step downhill (**optimiser step**, gradient descent from M04-L03).

![Five boxes in a row, joined by arrows: 1 zero_grad, 2 forward, 3 loss, 4 backward, 5 step. A long arrow leads from the last box back to the first, labelled next mini-batch.](training-loop.svg)

**Text description of the diagram.** Five boxes in a row, numbered 1 to 5: "zero_grad(): clear old gradients", "forward: model(x) = logits", "loss: loss_fn(logits, y)", "backward(): gradients appear" and "step(): weights move a bit". Arrows join each box to the next. A long arrow from the last box returns to the first, labelled "next mini-batch (repeat until the epoch ends)".

PyTorch's main tool is the **tensor**: a numpy-like array that can also *remember how it was computed*. That memory is what lets PyTorch compute the gradient for you (**autograd**): you call `.backward()` and the gradients appear in `.grad`. You never differentiate by hand.

## Worked example
The notebook contains the same steps. The output under each block is what Python really printed (torch 2.15.0, CPU).

### Step 1 -- tensors are numpy arrays with extra powers
A tensor has a shape and a **dtype** (the kind of number stored). `torch.from_numpy` converts a numpy array. Numpy defaults to 64-bit decimals; networks normally use 32-bit ones, so we convert with `.float()`.

```python
small = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
t64 = torch.from_numpy(small)
t32 = t64.float()
print('shape', tuple(t32.shape), '| dtypes:', t64.dtype, '->', t32.dtype)
print('row sums:', t32.sum(dim=1))
```

```text
shape (2, 3) | dtypes: torch.float64 -> torch.float32
row sums: tensor([ 6., 15.])
```

### Step 2 -- autograd
Create a tensor with `requires_grad=True`, compute something from it, call `.backward()`. For `y = 3x^2 + 1` the slope is `6x`, which is 12 at `x = 2`:

```python
a = torch.tensor(2.0, requires_grad=True)
b = 3 * a ** 2 + 1
b.backward()
print('value', b.item(), '| slope at a = 2:', a.grad.item())
```

```text
value 13.0 | slope at a = 2: 12.0
```

### Step 3 -- the data
`load_digits` is bundled with scikit-learn (no download): 1797 images of 8x8 pixels (integers 0 to 16) with labels 0-9. We divide by 16 so the inputs lie between 0 and 1, flatten each image to 64 numbers, and hold out part of the data as a test set that the network never trains on. (This split differs from the one in the exercises.)

```python
digits = load_digits()
X_all = (digits.data / 16.0).astype(np.float32)     # shape (1797, 64), float32
y_all = digits.target                               # integer labels 0..9
X_tr, X_te, y_tr, y_te = train_test_split(X_all, y_all, test_size=0.2, random_state=1, stratify=y_all)
Xtr, Xte = torch.from_numpy(X_tr), torch.from_numpy(X_te)
ytr, yte = torch.from_numpy(y_tr), torch.from_numpy(y_te)   # int64: class indices
print('train', tuple(Xtr.shape), Xtr.dtype, '| labels', ytr.dtype)
print('test ', tuple(Xte.shape), Xte.dtype, '| labels', yte.dtype)
```

```text
train (1437, 64) torch.float32 | labels torch.int64
test  (360, 64) torch.float32 | labels torch.int64
```

The notebook also plots one example image per digit. Inputs are `float32`; labels are `int64` class indices.

### Step 4 -- define the model
`nn.Sequential` chains layers. `nn.Linear(n_in, n_out)` holds a weight matrix and a bias vector; `nn.ReLU()` is the activation. The last layer gives 10 raw scores called **logits**, one per digit. Counting parameters:

```python
torch.manual_seed(0)
model = nn.Sequential(
    nn.Linear(64, 48), nn.ReLU(),
    nn.Linear(48, 24), nn.ReLU(),
    nn.Linear(24, 10),
)
print(model)
for name, p in model.named_parameters():
    print(f'{name:10s} shape {tuple(p.shape)}')
print('total parameters:', 64*48 + 48 + 48*24 + 24 + 24*10 + 10)    # weights plus biases of each Linear layer
print('logits for 4 images:', tuple(model(Xtr[:4]).shape))
```

```text
Sequential(
  (0): Linear(in_features=64, out_features=48, bias=True)
  (1): ReLU()
  (2): Linear(in_features=48, out_features=24, bias=True)
  (3): ReLU()
  (4): Linear(in_features=24, out_features=10, bias=True)
)
0.weight   shape (48, 64)
0.bias     shape (48,)
2.weight   shape (24, 48)
2.bias     shape (24,)
4.weight   shape (10, 24)
4.bias     shape (10,)
total parameters: 4546
logits for 4 images: (4, 10)
```

### Step 5 -- the loss in words
**Cross-entropy** is a penalty for giving low probability to the right digit. Softmax turns the logits into probabilities (positive, summing to 1); the loss is minus the natural logarithm of the probability given to the correct class. `nn.CrossEntropyLoss` does the softmax itself, so give it **raw logits** and `int64` labels:

```python
logits = torch.tensor([[2.0, 0.5, -1.0]])    # scores for 3 classes
target = torch.tensor([0])                   # the right class is 0
probs = torch.softmax(logits, dim=1)
print('probabilities:', probs.numpy().round(4))
print('by hand  -ln p(correct):', round(-float(torch.log(probs[0, 0])), 4))
print('CrossEntropyLoss(logits):', round(nn.CrossEntropyLoss()(logits, target).item(), 4))
print('wrongly given probabilities:', round(nn.CrossEntropyLoss()(probs, target).item(), 4))
```

```text
probabilities: [[0.7856 0.1753 0.0391]]
by hand  -ln p(correct): 0.2413
CrossEntropyLoss(logits): 0.2413
wrongly given probabilities: 0.7017
```

The last line is the mistake of applying softmax first: the loss is silently wrong (and cannot reach 0).

### Step 6 -- the training loop
The five steps from the diagram, for each mini-batch of 32 rows, repeated for 25 **epochs** (one epoch is one pass over the training set). A seeded `torch.Generator` makes the shuffling repeatable. The optimiser is plain SGD with learning rate 0.1.

```python
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
gen = torch.Generator().manual_seed(0)
batch_size, epochs = 32, 25
history = []

for epoch in range(epochs):
    model.train()
    order = torch.randperm(len(Xtr), generator=gen)          # shuffled row numbers
    total = 0.0
    for start in range(0, len(Xtr), batch_size):
        idx = order[start:start + batch_size]
        xb, yb = Xtr[idx], ytr[idx]
        optimizer.zero_grad()              # 1. forget the last batch's gradients
        loss = loss_fn(model(xb), yb)      # 2-3. forward pass and loss
        loss.backward()                    # 4. gradients by backpropagation
        optimizer.step()                   # 5. move every weight a little
        total += loss.item() * len(idx)
    history.append(total / len(Xtr))
    if epoch % 6 == 0 or epoch == epochs - 1:
        print(f'epoch {epoch + 1:2d}  mean loss {history[-1]:.4f}')
```

```text
epoch  1  mean loss 2.2874
epoch  7  mean loss 0.4110
epoch 13  mean loss 0.1647
epoch 19  mean loss 0.1123
epoch 25  mean loss 0.0748
```

The loss falls from 2.29 (about what random guessing among 10 classes gives: ln 10 is 2.30) to 0.07.

### Step 7 -- evaluate on held-out data
`model.eval()` puts layers in evaluation behaviour; `torch.no_grad()` stops PyTorch recording history, which we do not need when only predicting. The predicted digit is the class with the largest logit.

```python
model.eval()
with torch.no_grad():
    pred = model(Xte).argmax(dim=1)
acc = (pred == yte).float().mean().item()
print('test accuracy:', round(acc, 4), f'({int((pred == yte).sum())} of {len(yte)})')
wrong = (pred != yte).nonzero().ravel().tolist()
print('mistakes (true -> predicted):', [(int(yte[i]), int(pred[i])) for i in wrong])
```

```text
test accuracy: 0.9444 (340 of 360)
mistakes (true -> predicted): [(7, 8), (5, 8), (1, 8), (3, 5), (0, 4), (3, 8), (8, 2), (1, 6), (7, 9), (1, 9), (5, 9), (8, 1), (7, 4), (4, 7), (4, 6), (1, 8), (2, 6), (1, 6), (8, 1), (0, 4)]
```

The notebook also shows the mistakes as pictures. The mistakes are listed as text here because the pictures are not needed to follow the idea.

### Formal detail: dtypes, logits and optimisers
- **dtypes:** inputs `float32`; class labels `int64`; a `float64` input raises `RuntimeError: mat1 and mat2 must have the same dtype, but got Double and Float`.
- **logits vs probabilities:** the network outputs raw scores; `CrossEntropyLoss` applies log-softmax itself.
- **Seeds:** `torch.manual_seed(0)` fixes the starting weights, a seeded `Generator` fixes the shuffling, and `torch.use_deterministic_algorithms(True)` asks PyTorch to avoid non-repeatable operations. On a CPU with this small network the results are repeatable on the same library versions; other versions may differ a little, so the exercise checks use margins.

| Optimiser | Idea | When to use it |
|---|---|---|
| `SGD(lr=...)` | step straight downhill by learning rate times gradient | simple, needs a well-chosen learning rate |
| `SGD(lr=..., momentum=0.9)` | keep part of the previous step, which smooths the path | a common upgrade |
| `Adam(lr=...)` | adapts the step size of every weight separately | a good first choice; lr 0.001 to 0.01 usually works |

The notebook also has an optional (switched-off) cell that uses `DataLoader` for batching and writes the model as a class inheriting from `nn.Module`.

## Exercises
Do these in the notebook (Colab or Jupyter; PyTorch is needed, so the website's browser runner does not offer them). Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. A `NameError` means Python does not know one of the names: run your own cell first. When your answer is right, the check prints `Correct!`.

### Warm-up
**Tensors and autograd.** (1) `X_np` holds the 1797 digit images as numpy pixel values from 0 to 16. Make `X_tensor`: a `float32` tensor of these values divided by 16. (2) Create the tensor `x` with value 3.0 that records gradients, compute `y` as `x` squared, and call the backward step so that `x.grad` holds the slope of `y` at 3.

### Practice
**Define a model and count its parameters.** After the seed line, build `model` as an `nn.Sequential` with, in order, a linear layer from 64 inputs to 32 units, a ReLU, and a linear layer from 32 units to 10 outputs. Store the total number of parameters (weights and biases) in `n_params`, counted from the model (do not type the number).

### Challenge
**Train and evaluate.** The data, a model, the loss and a seeded generator are ready. Create `optimizer` as `Adam` with learning rate 0.01, train for 30 epochs with shuffled mini-batches of 64 (five steps per batch), append each epoch's mean loss to `train_losses`, then evaluate in eval mode without recording gradients and store the test accuracy in `test_acc`. The check requires at least 0.90 test accuracy and a falling loss.

## Common mistakes

### Forgetting `optimizer.zero_grad()`
**What happens:** training goes badly even though the code runs. **Why:** `backward()` *adds* new gradients to the stored ones, so old batches leak into each update (the notebook shows a gradient of 3.0 turning into 6.0). **Fix:** call `optimizer.zero_grad()` at the start of every iteration.

### Applying softmax before `CrossEntropyLoss`
**What happens:** the loss is wrong (in Step 5, 0.70 instead of 0.24). **Why:** the loss already applies log-softmax; doing it twice squashes the scores. **Fix:** give the loss the raw logits, and only compute probabilities (softmax) when you want to look at them.

### Wrong dtypes
**What happens:** `RuntimeError: mat1 and mat2 must have the same dtype`, or an error about labels. **Why:** numpy defaults to `float64`; the weights are `float32`, and class labels must be `int64` indices. **Fix:** `.float()` on inputs, and integer labels.

### Evaluating without `eval()` and `no_grad()`
**What happens:** wasted memory (the output still carries history: `requires_grad` is `True`), and layers such as dropout (a layer that randomly switches off units during training; not used here) would behave as in training. **Why:** PyTorch records operations unless told not to. **Fix:** `model.eval()` and `with torch.no_grad():` around prediction.

### Thinking you need a GPU
**What happens:** learners postpone trying PyTorch. **Why:** big models need GPUs; this one has 4546 parameters. **Fix:** run it on the CPU; the loop above takes seconds.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
import torch.nn as nn
layer = nn.Linear(4, 3)
print(layer.weight.numel() + layer.bias.numel())
```

<details><summary>Show answer</summary>

**Answer:** `15`

A Linear(4, 3) layer has a 3 x 4 weight matrix (12 numbers) and 3 biases, so 12 + 3 = 15 parameters.

</details>

**Question 2.** Which dtype should the class labels have when you use nn.CrossEntropyLoss?

- **A.** float32, like the inputs
- **B.** int64, holding class indices such as 0 to 9
- **C.** float64, like numpy's default
- **D.** a string naming the class

<details><summary>Show answer</summary>

**Answer:** B. int64, holding class indices such as 0 to 9

CrossEntropyLoss expects the labels as integer class indices (int64), and the inputs as float32 raw scores (logits). Float labels or float64 inputs raise errors or change the meaning.

</details>

**Question 3.** Which order is right inside the training loop for one mini-batch?

- **A.** backward, forward pass, loss, zero_grad, step
- **B.** forward pass and loss, step, backward, zero_grad
- **C.** zero_grad, forward pass and loss, backward, optimiser step
- **D.** step, zero_grad, forward pass, backward, loss

<details><summary>Show answer</summary>

**Answer:** C. zero_grad, forward pass and loss, backward, optimiser step

Clear the old gradients, compute predictions and the loss, backpropagate to get fresh gradients, then step. The step needs gradients to exist, and backward needs a loss.

</details>

**Question 4.** What goes wrong if you forget optimizer.zero_grad()?

- **A.** Nothing: PyTorch clears gradients automatically.
- **B.** The weights stay at their starting values.
- **C.** The loss becomes negative.
- **D.** The gradients of earlier batches add up with the new ones, so the updates are wrong.

<details><summary>Show answer</summary>

**Answer:** D. The gradients of earlier batches add up with the new ones, so the updates are wrong.

backward() adds to the .grad values already stored. Without zeroing, every update mixes in the gradients of all earlier batches, and training usually goes badly (the exercise check would catch it).

</details>

**Question 5.** Why evaluate with model.eval() and torch.no_grad()?

- **A.** It is required to get any output at all.
- **B.** It makes the model learn faster on the test set.
- **C.** PyTorch does not record gradient history, which saves memory and time, and layers that behave differently in training switch to evaluation behaviour.
- **D.** It randomly drops half of the test images.

<details><summary>Show answer</summary>

**Answer:** C. PyTorch does not record gradient history, which saves memory and time, and layers that behave differently in training switch to evaluation behaviour.

no_grad stops PyTorch from recording operations for backpropagation, which you do not need when only predicting. eval() puts layers such as dropout into evaluation behaviour. Neither changes the weights.

</details>


## Go deeper
- [PyTorch Tutorials: Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) -- PyTorch contributors; free public documentation, no account needed; BSD-3-Clause licence. The official first tutorial series. It uses the FashionMNIST images, which it downloads, so we only link to it.
- [PyTorch Tutorials: Build the Neural Network](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html) -- PyTorch contributors; free public documentation; BSD-3-Clause licence. Layers, `nn.Sequential` and `nn.Module` explained with a similar network.
- [PyTorch Tutorials: Optimizing Model Parameters](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html) -- PyTorch contributors; free public documentation; BSD-3-Clause licence. The training and test loop, loss functions and optimisers, written with `DataLoader`.
- Data credit: the Optical Recognition of Handwritten Digits data (scikit-learn `load_digits`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
