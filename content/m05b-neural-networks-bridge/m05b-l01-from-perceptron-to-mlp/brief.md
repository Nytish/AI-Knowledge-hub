---
lesson_id: M05B-L01
title: From perceptron to MLP
module: M05B
brief_status: approved
outcomes: [OUT-M05B-01]
objectives:
  - "You will be able to compute the output of a single artificial neuron by hand as a weighted sum plus bias passed through an activation (step, sigmoid or ReLU)."
  - "You will be able to show that one linear neuron cannot solve XOR and that a two-layer network with given weights can, by running its forward pass in numpy matrices."
  - "You will be able to train scikit-learn's MLPClassifier on curved data and explain hidden layers, activations and training by gradient descent with backpropagation in plain words."
prerequisites: [M04-L03, M00-L03]
recommended: []
duration_minutes: 80
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "XOR as a light switch puzzle: a corridor lamp with two switches is on when exactly one switch is up, which no single straight line can decide."
  alternatives:
    - region: india
      description: "Approving a crop-insurance claim only when exactly one of two weather alarms fired (an XOR-like rule), as a story for why one neuron is not enough."
    - region: global
      description: "Two interleaving half-moons of points (make_moons), where a linear model fails and a small network succeeds."
datasets:
  - name: "XOR truth table (4 rows)"
    source: "Written in the notebook."
    license_status: synthetic-original
  - name: "make_moons (n_samples=300, noise=0.2, random_state=0)"
    source: "Generated in the notebook by sklearn.datasets.make_moons."
    license_status: synthetic-original
resources_to_verify: [RES-SKLEARN-NEURAL-NETWORKS, RES-NUMPY-DOCS]
misconceptions:
  - "Thinking artificial neurons work like brain cells; they are simple weighted sums with a squashing function."
  - "Believing stacking linear layers without an activation adds power; two linear layers in a row are still one linear map."
  - "Expecting more layers to always help; a small network can already overfit small data."
  - "Thinking backpropagation is a different learning rule from gradient descent; it is the efficient way to compute the gradients that gradient descent uses (M04-L03)."
  - "Forgetting to scale inputs before training a network."
exercise_plan:
  warm-up: "Write neuron(x, w, b, activation) for 'step', 'sigmoid' and 'relu'. Check: given inputs produce the expected outputs within 1e-12 (for example relu(-1.5) == 0, sigmoid(0) == 0.5)."
  practice: "Given weights for a 2-2-1 step-activation network (hidden OR and AND units, output OR-and-not-AND), compute the forward pass on all four XOR inputs with numpy matrix products. Check: outputs == [0, 1, 1, 0] exactly and hidden activations match the expected 4x2 array."
  challenge: "On make_moons (test_size=0.3, random_state=0, stratify=y), fit sklearn Perceptron(random_state=0) and MLPClassifier(hidden_layer_sizes=(32, 32), max_iter=2000, random_state=0). Check: accuracies equal the reference within 1e-9 and the MLP beats the perceptron by at least 0.1 (reference run: about 0.80 vs 0.98)."
quiz_focus:
  - "Predict the output of relu(2*1.0 + (-1)*3.0 + 0.5) (predict-output, executed) -- objective 1"
  - "What does the bias do in a neuron? (single-choice) -- objective 1"
  - "Why can a single neuron not solve XOR? (single-choice; linear boundary) -- objective 2"
  - "Two linear layers with no activation equal what? (single-choice) -- objective 2"
  - "Backpropagation vs gradient descent: which statement is right? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, matplotlib, scikit-learn]
  colab_primer: false
  estimated_runtime_seconds: 25
accessibility:
  - "The neuron and network diagrams have full text descriptions (inputs, weights, sum, activation, output) and the XOR table is printed as text."
  - "Decision-boundary plots use marker shapes as well as colours and have text descriptions."
  - "Every formula is first written in words; matrix shapes are printed next to each step."
  - "Reading works on a phone; running needs Colab or local Python (D-053)."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M05B-L01 From perceptron to MLP

## Summary
The learner builds the idea of a neural network from one neuron to a multi-layer perceptron (MLP) and sees why hidden layers matter. It opens the bridge module towards PyTorch (M05B-L02), embeddings and transformers.

## Learner profile and prerequisites
- Knows gradient descent from scratch (M04-L03) and vectors/matrix products (M00-L03); via the chain also MSE and splits.
- Logistic regression (M04-L04) is not required: the sigmoid is introduced here from scratch, with a note for learners who have seen it.

## Learning objectives
1. One neuron by hand. Evidence: warm-up; quiz q1, q2.
2. XOR and the forward pass. Evidence: practice; quiz q3, q4.
3. MLP training in words and code. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** the two-switch corridor lamp (XOR).
- **Alternatives:** crop-insurance alarms (India) and make_moons (global).

## Teaching sequence
1. **Hook (5 min):** the corridor lamp puzzle; try to draw one line that separates on from off.
2. **Intuition (15 min):** a neuron as "weighted vote plus threshold"; activations; why one line fails XOR.
3. **Worked example (25 min):** hand-set two-layer network solves XOR; forward pass as matrix products with shapes printed; ReLU vs sigmoid.
4. **Formal detail (15 min):** layers, parameters count, loss, backpropagation as the chain rule giving gradients for gradient descent (no derivation); MLPClassifier on moons.
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. The "stacked linear layers" point has a numpy demo (W2 @ W1 is one matrix).

## Exercise plan
- **Warm-up:** neuron function (objective 1).
- **Practice:** XOR forward pass (objective 2).
- **Challenge:** Perceptron vs MLP on moons (objective 3).
Calibration note: MLPClassifier((16,), adam) reached only about 0.81 on this split, so the brief specifies (32, 32), which reached about 0.98.

## Quiz plan
Five questions: two each for objectives 1 and 2, one for objective 3. q1 is predict-output and executed.

## Notebook plan
- numpy, matplotlib, scikit-learn; no PyTorch yet.
- Cells: neuron, activations plot, XOR table, hand network, stacked-linear demo, MLP on moons, exercises, quiz, summary.
- About 25 s on CPU.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-NEURAL-NETWORKS -- User Guide 1.17 Neural network models (supervised) | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-NUMPY-DOCS -- NumPy: the absolute basics for beginners | public documentation | BSD-3-Clause (catalogue: licence-source-verified) | link |
Data: all generated or hand-written.

## Accessibility and low-bandwidth
See the front matter.

## Risks and open questions
1. Backpropagation is described, not derived; a derivation could be an optional appendix later. Confirm.
2. The historic perceptron learning rule is shown in one cell only. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
