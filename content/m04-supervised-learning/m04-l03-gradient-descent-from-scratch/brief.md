---
lesson_id: M04-L03
title: Gradient descent from scratch
module: M04
brief_status: approved
outcomes: [OUT-M04-05]
objectives:
  - "You will be able to explain a gradient descent step as 'move each parameter a small step against the slope of the loss' and compute one update by hand."
  - "You will be able to implement batch gradient descent for linear regression with MSE in numpy and reach the least-squares solution within a stated tolerance."
  - "You will be able to diagnose a learning rate that is too small, about right or too large from the loss history, and explain why scaled features make gradient descent behave better."
prerequisites: [M04-L02, M00-L05]
recommended: []
duration_minutes: 90
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: "Learning the flat-price model from M04-L02 (area and bedrooms, standardised) by walking downhill on the MSE loss instead of calling LinearRegression."
  alternatives:
    - region: global
      description: "A hiker in fog who can only feel the slope under their feet and takes steps downhill; the step length is the learning rate."
    - region: global
      description: "Tuning one oven temperature knob: each bake tells you whether to turn up or down and roughly by how much."
datasets:
  - name: "Synthetic flat prices (area_sqft, bedrooms, price_lakh), 200 rows"
    source: "Generated in the notebook with numpy.random.default_rng(0); features standardised with mean and standard deviation."
    license_status: synthetic-original
resources_to_verify: [RES-SKLEARN-SGD, RES-NUMPY-BROADCASTING, RES-NUMPY-DOCS]
misconceptions:
  - "Thinking a bigger learning rate always reaches the answer faster; past a limit the loss grows and the parameters blow up."
  - "Stepping in the direction of the gradient instead of against it (a sign error)."
  - "Forgetting to update the bias, or updating weights one at a time with partly updated values."
  - "Expecting gradient descent to find a different, better answer than least squares for linear regression; for this convex loss both meet at the same solution."
  - "Skipping feature scaling; with features in square feet and bedrooms the loss surface is a long narrow valley and progress is very slow."
exercise_plan:
  warm-up: "For loss f(w) = (w - 3)**2, write grad(w) and do one step from w = 0 with lr = 0.1. Check: grad(0) == -6 and new w == 0.6 within 1e-12."
  practice: "Implement gradient_descent(X, y, lr, n_iters) returning w, b and the loss history for standardised flat data. Check: with lr=0.1 and 200 iterations, w and b match np.linalg.lstsq within 1e-2 and the loss history never increases."
  challenge: "Run lr in [0.001, 0.1, 0.6] for 200 iterations and label each run 'too small', 'good' or 'diverges' from its history (rule given: diverges if the final loss exceeds the first; too small if the final loss is still above 10x the least-squares loss). Check: labels == ['too small', 'good', 'diverges'] (reference run confirms this ordering)."
quiz_focus:
  - "Predict w after one step: w=2, gradient 4, lr=0.25 (predict-output, executed) -- objective 1"
  - "Why the minus sign in w = w - lr*grad (single-choice; direction misconception) -- objective 1"
  - "Which line updates the bias correctly in the given loop? (single-choice, code reading) -- objective 2"
  - "Loss curve shapes: match flat, smooth decrease and exploding curves to learning rates (single-choice) -- objective 3"
  - "True/false: scaling features changes the least-squares solution's predictions (it does not; it changes the path) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, matplotlib]
  colab_primer: false
  estimated_runtime_seconds: 20
accessibility:
  - "The loss-curve and contour plots have text descriptions; final losses for each learning rate are also printed as a table."
  - "Curves differ by line style and labels, not colour alone; log-scale axes are stated in the caption."
  - "Every formula (gradient of MSE, update rule) is first said in words and computed on two numbers before vectors."
  - "Reading works on a phone; running needs Colab or local Python (D-053)."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M04-L03 Gradient descent from scratch

## Summary
The learner opens the "black box" of fitting: they write gradient descent in numpy and watch it reach the same answer as least squares. It is the engine behind logistic regression (M04-L04), boosting (M05-L03) and neural networks (M05B).

## Learner profile and prerequisites
- Knows slopes and derivatives as "rate of change" (M00-L05) and MSE from M04-L02; uses numpy arrays and broadcasting (via M03/M02).
- Must not assume partial-derivative notation; gradients are introduced as "one slope per parameter", checked numerically with a finite difference.

## Learning objectives
1. Explain and hand-compute one update. Evidence: warm-up; quiz q1, q2.
2. Implement batch GD that matches lstsq. Evidence: practice; quiz q3.
3. Diagnose learning rates and scaling. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** the M04-L02 flat-price model, now trained by hand.
- **Alternatives (global):** the foggy-hillside hiker and the oven knob, used in the intuition section only.

## Teaching sequence
1. **Hook (5 min):** LinearRegression gave numbers instantly; how could a computer find them by trial and improvement?
2. **Intuition (15 min):** one parameter, loss (w - 3)**2 plotted; step against the slope; finite-difference slope check.
3. **Worked example (30 min):** two weights and a bias on standardised data; vectorised gradient of MSE; loss history plot; compare with np.linalg.lstsq.
4. **Formal detail (15 min):** update rule in symbols; learning-rate regimes on a contour plot; unscaled vs scaled features; a note that SGD uses mini-batches (M05B-L02).
5. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. The notebook shows a sign-error run (loss rises) and an unscaled run (very slow) next to the correct one.

## Exercise plan
- **Warm-up:** single-parameter update (objective 1).
- **Practice:** full numpy implementation, tolerance vs lstsq (objective 2).
- **Challenge:** classify three learning rates by rule (objective 3). Calibration run: lr 0.001 is far from the solution after 200 steps, lr 0.1 is within about 1e-3, lr 0.6 diverges.
No randomness inside GD (zeros initialisation); data from default_rng(0).

## Quiz plan
Five questions: two for objective 1, one for objective 2, two for objective 3. q1 is predict-output and executed.

## Notebook plan
- numpy and matplotlib only; scikit-learn is not needed (lstsq is the reference).
- Cells: 1-D demo, data, vectorised GD, comparison, learning-rate and scaling demos, three exercise pairs, quiz, summary.
- About 20 s on CPU (calibration of the three runs took well under 1 s).

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-SGD -- User Guide 1.5 Stochastic Gradient Descent | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-NUMPY-BROADCASTING -- NumPy user guide, Broadcasting | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-NUMPY-DOCS -- NumPy: the absolute basics for beginners | public documentation | BSD-3-Clause (catalogue: licence-source-verified) | link |
Data: synthetic, original.

## Accessibility and low-bandwidth
See the front matter. Three small plots; no animation, so the page stays light.

## Risks and open questions
1. Duration is at the 90-minute limit; if drafting runs long, the contour plot moves to an optional extra. Confirm.
2. The MSE gradient uses the factor 2/n; the lesson states it and does not drop the 2. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
