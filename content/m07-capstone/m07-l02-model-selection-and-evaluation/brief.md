---
lesson_id: M07-L02
title: Model selection and evaluation
module: M07
brief_status: approved
outcomes:
- OUT-M07-02
- OUT-M07-03
objectives:
- You will be able to compare a baseline and at least two candidate models with cross-validation inside scikit-learn
  Pipelines, using the metric chosen in the project scope.
- You will be able to tune one hyperparameter with GridSearchCV on the training data and evaluate the chosen model
  on the untouched test set exactly once.
- You will be able to report results honestly with the mean and spread across folds, a confusion matrix, an analysis
  of typical errors and a limitations statement.
prerequisites:
- M07-L01
recommended: []
duration_minutes: 90
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: Choosing between a baseline, logistic regression and a random forest for the late-delivery project
      from M07-L01.
  alternatives:
  - region: india
    description: Selecting a model for the synthetic crop-yield category project, where misclassifying 'low' as
      'high' is the costly error.
  - region: global
    description: Comparing models on scikit-learn's bundled wine data, where several models score almost the same.
datasets:
- name: Late-delivery orders (synthetic, seeded; same generator as M07-L01)
  source: Generated in the notebook with numpy, fixed seed
  license_status: synthetic-original
- name: Wine recognition data via sklearn.datasets.load_wine (optional)
  source: Bundled with scikit-learn (no download); data licence not yet confirmed
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
resources_to_verify:
- RES-SKLEARN-CROSS-VALIDATION
- RES-SKLEARN-GRID-SEARCH
- RES-SKLEARN-MODEL-EVAL
misconceptions:
- Choosing the model with the best test score; reusing the test set for selection makes the final number optimistic.
- A 0.01 difference in mean score proves one model is better; compare it with the spread across folds.
- A more complex model is always better; the baseline and simple models often come close and are easier to explain.
- Scaling the data before cross-validation outside the Pipeline; this leaks information between folds.
- One metric tells the whole story; the confusion matrix shows which errors happen.
exercise_plan:
  warm-up: 'Score a DummyClassifier baseline with 5-fold stratified cross-validation (fixed seed) on the training
    set. Check: mean F1 equals the precomputed value to 1e-9.'
  practice: 'Build Pipelines for LogisticRegression and RandomForestClassifier and return a dict {name: (mean, std)}
    from cross_val_score. Check: keys, and values equal to precomputed results to 1e-6.'
  challenge: 'Write select_and_test(X_train, y_train, X_test, y_test) that tunes C with GridSearchCV on the training
    data only and returns best C, CV score, test score and confusion matrix. Check: best C is in the grid and equals
    the reference, test score equals the refit model''s score on the test set, matrix sums to the test size.'
quiz_focus:
- Why is the test set used only once? (single-choice) -- objective 2
- 'Models score 0.81 +/- 0.03 and 0.82 +/- 0.04: is the second clearly better? (single-choice) -- objective 1'
- Where must the scaler go to avoid leakage in cross-validation? (single-choice) -- objective 1
- Predict the sum of a confusion matrix for 200 test rows (predict-output, executed) -- objective 3
- Which statement is an honest limitation? (single-choice) -- objective 3
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - scikit-learn
  colab_primer: false
  estimated_runtime_seconds: 45
accessibility:
- Cross-validation folds are explained with a text diagram (rows of letters) and a printed table of fold scores.
- The confusion matrix is printed as a labelled text table; any heatmap repeats the numbers in the cells and is
  not colour-only.
- Runtime is kept under a minute on a basic laptop CPU by small grids and small data.
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M07-L02 Model selection and evaluation

## Summary
The learner selects a model for their capstone in a way they can defend: baseline first, cross-validated comparisons in Pipelines, tuning on training data only, and one final test. Results are reported with spread, error analysis and limitations. This produces the evidence documented in M07-L03.

## Learner profile and prerequisites
- Requires M07-L01 (scope, clean data, split); scikit-learn estimators, metrics, cross-validation (M05-L01) and tuning (M05-L04).
- Must not assume: GPU, large data, or deep learning; tabular models are enough.

## Learning objectives
1. Cross-validated comparison in Pipelines. Evidence: warm-up, practice; quiz q2, q3.
2. Tuning on training data, single test evaluation. Evidence: challenge; quiz q1.
3. Honest reporting. Evidence: challenge output, worked report; quiz q4, q5.

## Context examples
- **Primary (global):** late-delivery models from M07-L01.
- **Alternative (India):** synthetic crop-yield categories with an asymmetric error cost.
- **Alternative (global):** bundled wine data where models tie.

## Teaching sequence
1. **Hook (5 min):** two teams report 0.82 and 0.84; which result would you trust?
2. **Baseline and Pipelines (20 min):** DummyClassifier, Pipelines, stratified K-fold, mean and std.
3. **Tuning (20 min):** GridSearchCV on training data; the test set as a sealed envelope.
4. **Reporting (20 min):** confusion matrix, looking at misclassified rows, a results table, limitations.
5. **Exercises and quiz (25 min).**

## Common misconceptions
See the front matter. A worked "what not to do" cell shows test-set reuse inflating a score.

## Exercise plan
- **Warm-up:** baseline CV score. **Practice:** two-model comparison dict. **Challenge:** tune, test once, return report items.
Reference values are computed when authoring with fixed seeds; checks fail on the `...` starter and pass on the reference solution.

## Quiz plan
Two questions each for objectives 1 and 3, one for objective 2. The confusion-matrix predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- numpy and scikit-learn; synthetic data regenerated with the M07-L01 generator (copied into the notebook so it stands alone).
- Cells: setup, data, baseline, pipelines and CV, grid search, final test, report, three exercise pairs, quiz, summary. Runtime target under 60 s.

## Resources and licences
- RES-SKLEARN-CROSS-VALIDATION, RES-SKLEARN-GRID-SEARCH, RES-SKLEARN-MODEL-EVAL (proposed in resources/pending/WO-A4.yaml; scikit-learn docs, expected BSD-3-Clause, unverified) -- link.
Data: synthetic-original; optional `load_wine` (unverified data licence, not redistributed).

## Accessibility and low-bandwidth
See the front matter. All results are text; charts are optional extras.

## Risks and open questions
1. Random-forest results can differ slightly across scikit-learn versions; checks use tolerances and fixed `random_state`.
2. Two outcomes in one 90-minute lesson; documentation detail is left to M07-L03.
3. Resources unverified; verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
