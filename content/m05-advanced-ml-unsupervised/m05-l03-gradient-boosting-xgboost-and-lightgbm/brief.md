---
lesson_id: M05-L03
title: Gradient boosting, XGBoost and LightGBM
module: M05
brief_status: approved
outcomes:
- OUT-M05-02
- OUT-M05-05
objectives:
- You will be able to explain boosting as adding small trees one after another, each fitted to the current errors
  and scaled by a learning rate, and carry out one boosting round by hand.
- You will be able to train an XGBoost classifier through its scikit-learn interface with early stopping on a validation
  set and report the best number of trees.
- You will be able to compare HistGradientBoosting, XGBoost and LightGBM fairly on the same cross-validation splits
  and report mean accuracy and fit time.
prerequisites:
- M05-L02
recommended: []
duration_minutes: 90
difficulty: advanced
context_examples:
  primary:
    region: india
    description: Loan default scoring for a lender, where gradient-boosted trees are a common strong model for table-shaped
      data (synthetic borrowers).
  alternatives:
  - region: global
    description: Tumour classification on bundled breast-cancer data, used for the fair three-library comparison.
  - region: global
    description: 'A golfer approaching the hole: each shot corrects the remaining distance, and smaller shots near
      the end avoid overshooting (learning rate).'
datasets:
- name: load_breast_cancer (bundled with scikit-learn)
  source: sklearn.datasets.load_breast_cancer(); copy of the UCI Breast Cancer Wisconsin (Diagnostic) data per DESCR.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
- name: Synthetic loan default (make_classification, n_samples=2000, random_state=0)
  source: Generated in the notebook by sklearn.datasets.make_classification.
  license_status: synthetic-original
- name: Ten hand-written (x, y) points for the manual boosting round
  source: Written in the notebook.
  license_status: synthetic-original
resources_to_verify:
- RES-XGBOOST-BOOSTED-TREES-INTRO
- RES-LIGHTGBM-PYTHON-INTRO
- RES-SKLEARN-ENSEMBLE
misconceptions:
- Thinking boosting trains trees independently like a random forest; each tree depends on the errors of the ones
  before.
- Adding more trees without early stopping; unlike forests, boosting can overfit as rounds increase.
- Using the test set for early stopping, which leaks it into training; use a separate validation split.
- Believing XGBoost or LightGBM is always better than scikit-learn's HistGradientBoosting; on small data they are
  often within noise of each other.
- Raising the learning rate to 'train faster' without lowering the number of trees, then getting worse validation
  scores.
exercise_plan:
  warm-up: 'On ten given points, start from the mean, compute residuals, fit DecisionTreeRegressor(max_depth=1)
    to them and update predictions with learning rate 0.5. Check: new MSE equals the reference within 1e-9 and is
    lower than the starting MSE (reference: 6.09 to about 2.12).'
  practice: 'Split load_breast_cancer into train/validation/test (random_state=0, stratified); fit XGBClassifier(n_estimators=500,
    learning_rate=0.05, max_depth=3, early_stopping_rounds=20, random_state=0) with eval_set on validation. Check:
    best_iteration < 500 and test accuracy >= 0.92 (reference run: best_iteration 73, test about 0.94).'
  challenge: 'With StratifiedKFold(5, shuffle=True, random_state=0) compute mean CV accuracy and fit time for HistGradientBoostingClassifier,
    XGBClassifier and LGBMClassifier (fixed settings given, random_state=0). Check: dict has the three keys, each
    accuracy equals the reference within 0.01 and all three lie within 0.03 of each other.'
quiz_focus:
- 'Forest vs boosting: which builds trees in sequence? (single-choice) -- objective 1'
- 'Predict the new prediction: start 5.0, tree output 2.0, learning rate 0.1 (predict-output, executed) -- objective
  1'
- What does early_stopping_rounds=20 do? (single-choice) -- objective 2
- Which data should eval_set use? (single-choice; leakage) -- objective 2
- 'Three libraries score 0.970, 0.975, 0.970 in 5-fold CV: what is a fair conclusion? (single-choice) -- objective
  3'
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - pandas
  - matplotlib
  - scikit-learn
  - xgboost
  - lightgbm
  colab_primer: false
  estimated_runtime_seconds: 45
accessibility:
- The residual-fitting diagram and the validation-loss curve have text descriptions; the comparison is printed as
  a table.
- Lines differ by style and label, not colour alone.
- Boosting is explained in words and with a 10-point worked example before any notation.
- Reading works on a phone; running needs Colab or local Python (D-053).
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M05-L03 Gradient boosting, XGBoost and LightGBM

## Summary
The learner understands and uses gradient-boosted trees, often the strongest models for table-shaped data, and meets the two most used libraries. It connects gradient descent (M04-L03) with trees (M04-L05).

## Learner profile and prerequisites
- Knows random forests (M05-L02), cross-validation (M05-L01) and, through the chain, gradient descent (M04-L03).
- Must not assume second-order gradients or XGBoost internals; "gradient" is explained as "fit the errors".

## Learning objectives
1. Boosting by hand. Evidence: warm-up; quiz q1, q2.
2. XGBoost with early stopping. Evidence: practice; quiz q3, q4.
3. Fair library comparison. Evidence: challenge; quiz q5.

## Context examples
- **Primary (India):** synthetic loan default scoring.
- **Alternatives (global):** breast-cancer data for comparison; the golfer analogy for learning rate.

## Teaching sequence
1. **Hook (5 min):** a forest votes in parallel; could trees instead learn from each other's mistakes?
2. **Intuition (15 min):** golfer analogy; manual boosting on ten points with a plot after each round.
3. **Worked example (30 min):** sklearn GradientBoosting/HistGradientBoosting; XGBoost with early stopping; LightGBM equivalent; validation-loss curve.
4. **Formal detail (15 min):** learning rate x number of trees; depth; why "gradient" (residuals are the negative gradient of squared error); library differences in one table.
5. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. Early stopping on test data is shown as a "wrong vs right" pair.

## Exercise plan
- **Warm-up:** one manual boosting round (objective 1).
- **Practice:** XGBoost early stopping (objective 2).
- **Challenge:** three-library CV comparison (objective 3). Reference run: all three about 0.97, fit times below 1 s each.
Fixed seeds; library versions recorded in the notebook's first cell.

## Quiz plan
Five questions: two each for objectives 1 and 2, one for objective 3. q2 is predict-output and executed.

## Notebook plan
- numpy, pandas, matplotlib, scikit-learn, xgboost, lightgbm (CPU wheels; LightGBM verbose=-1).
- Cells: manual boosting, sklearn boosting, XGBoost, LightGBM, comparison, exercises, quiz, summary.
- About 45 s on CPU (calibration of practice and challenge took about 2 s).

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-XGBOOST-BOOSTED-TREES-INTRO -- XGBoost docs "Introduction to Boosted Trees" | public documentation | expected Apache-2.0 (unverified) | link |
| RES-LIGHTGBM-PYTHON-INTRO -- LightGBM docs "Python-package Introduction" | public documentation | expected MIT (unverified) | link |
| RES-SKLEARN-ENSEMBLE -- User Guide 1.11 Ensembles | public documentation | expected BSD-3-Clause (unverified) | link |
Data: load_breast_cancer bundled, data licence unverified; loan data generated.

## Accessibility and low-bandwidth
See the front matter. Colab may need `pip install` for lightgbm/xgboost if absent; the cell is shown and explained.

## Risks and open questions
1. XGBoost's API moved early_stopping_rounds to the constructor in recent versions; the notebook pins behaviour to the installed version and checks it. Confirm pinning policy.
2. Accuracy differences across platforms: challenge tolerance 0.01 allows small library/platform variation. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
