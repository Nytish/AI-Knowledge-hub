---
lesson_id: M05B-L02
title: Training a network in PyTorch
module: M05B
brief_status: approved
outcomes:
- OUT-M05B-02
objectives:
- You will be able to turn numpy data into PyTorch tensors with the right dtype and define a small MLP with nn.Sequential,
  stating its number of parameters.
- You will be able to write a mini-batch training loop (forward pass, cross-entropy loss, zero_grad, backward, optimiser
  step) with a fixed seed.
- You will be able to evaluate the trained network on held-out data in eval mode under torch.no_grad and reach at
  least 0.90 test accuracy on the 8x8 digits.
prerequisites:
- M05B-L01
recommended: []
duration_minutes: 90
difficulty: advanced
context_examples:
  primary:
    region: global
    description: Reading handwritten digits (0-9) from tiny 8x8 images, the classic first network task, here in
      a CPU-friendly size (bundled digits data).
  alternatives:
  - region: india
    description: Reading handwritten amounts on paper forms such as bank deposit slips or exam mark sheets; the
      same task at larger scale (story only, no real forms used).
  - region: global
    description: Postal-code reading on envelopes, the historic motivation for digit recognition (story only).
datasets:
- name: load_digits (bundled with scikit-learn, 1797 images of 8x8 pixels, 10 classes)
  source: sklearn.datasets.load_digits(); installed with scikit-learn, no download; DESCR states it is a copy of
    the test set of the UCI handwritten digits data.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
resources_to_verify:
- RES-PYTORCH-TUTORIALS
- RES-PYTORCH-BUILD-MODEL
- RES-PYTORCH-OPTIMIZATION
misconceptions:
- Forgetting optimizer.zero_grad(), so gradients from earlier batches add up.
- Applying softmax before nn.CrossEntropyLoss; the loss expects raw scores (logits) and applies log-softmax itself.
- Passing float64 numpy arrays or float class labels; inputs should be float32 and targets int64 class indices.
- Evaluating without model.eval() and torch.no_grad(), wasting memory and, for some layers, changing behaviour.
- Thinking a GPU is required; this network trains on a CPU in well under a second per few epochs.
exercise_plan:
  warm-up: 'Convert X/16 from load_digits to a float32 tensor and use autograd to get the derivative of y = x**2
    at x = 3. Check: tensor shape (1797, 64), dtype torch.float32, and gradient == 6.0.'
  practice: 'Build nn.Sequential(Linear(64, 32), ReLU(), Linear(32, 10)) after torch.manual_seed(0) and count its
    parameters. Check: n_params == 2410 and the output shape for a batch of 5 is (5, 10).'
  challenge: 'Split digits (test_size=0.25, random_state=0, stratify=y), train 30 epochs with Adam(lr=0.01), batch
    size 64 and a seeded torch.Generator for shuffling; evaluate in eval mode. Check: test accuracy >= 0.90 (reference
    run about 0.97 in under 1 s) and the loss after the last epoch is lower than after the first.'
quiz_focus:
- Predict the parameter count of nn.Linear(4, 3) (predict-output, executed) -- objective 1
- Which dtype should class labels have for CrossEntropyLoss? (single-choice) -- objective 1
- Put the five training-loop lines in the right order (ordering) -- objective 2
- What goes wrong without zero_grad()? (single-choice) -- objective 2
- Why use torch.no_grad() during evaluation? (single-choice) -- objective 3
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - matplotlib
  - scikit-learn
  - torch
  colab_primer: false
  estimated_runtime_seconds: 40
accessibility:
- The loss curve and the grid of example digits with predictions have text descriptions; final metrics are printed
  as text.
- Misclassified digits are listed as text (true vs predicted) as well as shown as images.
- Each loop line is explained in a plain sentence; tensor shapes are printed after every step.
- Reading works on a phone; running needs Colab or local Python (D-053); the CPU build of PyTorch is enough.
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M05B-L02 Training a network in PyTorch

## Summary
The learner writes the standard PyTorch training loop and trains a digit classifier on a CPU. This loop is the template for every later deep-learning example, including embeddings (M05B-L03).

## Learner profile and prerequisites
- Knows neurons, layers, activations and the idea of backpropagation (M05B-L01) and gradient descent (M04-L03, via the chain).
- Has not used PyTorch; must not assume a GPU, CUDA, or Python classes beyond the M01 level (nn.Sequential avoids writing a class; nn.Module subclassing is shown once as optional).

## Learning objectives
1. Tensors and a model definition. Evidence: warm-up, practice; quiz q1, q2.
2. The training loop. Evidence: challenge; quiz q3, q4.
3. Evaluation in eval/no_grad mode. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** 8x8 handwritten digits.
- **Alternatives:** handwritten amounts on Indian forms and postal codes, as stories only (no real documents).

## Teaching sequence
1. **Hook (5 min):** MLPClassifier hid the loop; PyTorch shows every step.
2. **Intuition (15 min):** tensors as numpy arrays that remember how they were computed; autograd on y = x**2.
3. **Worked example (35 min):** data to tensors; nn.Sequential; cross-entropy in words ("penalty for low probability on the right digit"); mini-batch loop; loss curve; evaluation.
4. **Formal detail (10 min):** dtypes, logits vs probabilities, optimiser choices (SGD vs Adam) in one table, seeds and determinism on CPU.
5. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. Each one has a short "this breaks, here is why" cell, written so the notebook still runs top to bottom.

## Exercise plan
- **Warm-up:** tensors and autograd (objective 1).
- **Practice:** model and parameter count (objective 1).
- **Challenge:** full training and evaluation (objectives 2, 3).
torch.manual_seed(0) and a seeded Generator; accuracy check uses a margin (>= 0.90) to tolerate platform differences.

## Quiz plan
Five questions: two each for objectives 1 and 2, one for objective 3. q1 is predict-output and executed (answer 15).

## Notebook plan
- numpy, matplotlib, scikit-learn (data loading only), torch (CPU wheel); no downloads, no torchvision datasets.
- Cells: tensors, autograd, data, model, loop, curve, evaluation, error gallery, exercises, quiz, summary.
- About 40 s on CPU (calibration: 30 epochs in about 0.3 s).

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-PYTORCH-TUTORIALS -- Learn the Basics (intro) | public documentation | BSD-3-Clause (catalogue: licence-source-verified) | link |
| RES-PYTORCH-BUILD-MODEL -- "Build the Neural Network" tutorial | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-PYTORCH-OPTIMIZATION -- "Optimizing Model Parameters" tutorial | public documentation | expected BSD-3-Clause (unverified) | link |
Data: load_digits bundled, data licence unverified (RES-SKLEARN-TOY-DATASETS).

## Accessibility and low-bandwidth
See the front matter. Colab already includes PyTorch; local installs should use the CPU wheel (smaller download), stated in the notebook.

## Risks and open questions
1. The official tutorials use FashionMNIST with a download; we only link them and use bundled digits. Confirm.
2. DataLoader/TensorDataset are shown as an optional alternative to manual batching. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
