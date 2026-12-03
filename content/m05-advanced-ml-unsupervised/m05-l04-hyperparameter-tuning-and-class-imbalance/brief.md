---
lesson_id: M05-L04
title: Hyperparameter tuning and class imbalance
module: M05
brief_status: approved
outcomes:
- OUT-M05-03
- OUT-M05-07
objectives:
- You will be able to tune hyperparameters with GridSearchCV or RandomizedSearchCV over a whole Pipeline, so that
  preprocessing is refit inside each fold and the test set stays untouched.
- You will be able to handle an imbalanced target with stratified splits, class_weight='balanced' and a suitable
  metric (recall, F1 or average precision) instead of accuracy.
- You will be able to report a final model honestly by evaluating it once on the held-out test set and explaining
  why the best cross-validation score is optimistic.
prerequisites:
- M05-L03
recommended: []
duration_minutes: 90
difficulty: advanced
context_examples:
  primary:
    region: india
    description: Detecting the roughly 5% of loan applicants who will default (synthetic, imbalanced), where the
      business cares most about catching defaulters.
  alternatives:
  - region: global
    description: Card-fraud screening, where fraud is a tiny fraction of transactions (same synthetic generator,
      different story).
  - region: global
    description: Tuning a model on bundled breast-cancer data to show a balanced-class search for comparison.
datasets:
- name: Imbalanced synthetic loan default (make_classification, n_samples=3000, weights=[0.95], random_state=0)
  source: Generated in the notebook by sklearn.datasets.make_classification.
  license_status: synthetic-original
- name: load_breast_cancer (bundled with scikit-learn)
  source: sklearn.datasets.load_breast_cancer(); copy of the UCI Breast Cancer Wisconsin (Diagnostic) data per DESCR.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
resources_to_verify:
- RES-SKLEARN-GRID-SEARCH
- RES-SKLEARN-MODEL-EVALUATION
misconceptions:
- Tuning on the test set (or scaling before the search), which makes the reported score optimistic.
- Reporting best_score_ as the expected real-world score; it is the maximum of many noisy estimates.
- Optimising accuracy on imbalanced data; the search then prefers models that ignore the rare class.
- 'Thinking class_weight=''balanced'' is free; it usually raises recall and lowers precision (reference run: recall
  about 0.59 to 0.85, F1 about 0.69 to 0.42).'
- Oversampling before splitting, so copies of the same minority rows land in both training and validation folds.
- Expecting a bigger grid to always help; cost multiplies and the chance of fitting noise grows.
exercise_plan:
  warm-up: 'Compute how many model fits GridSearchCV performs for a grid of 3 x 4 settings with 5-fold CV, before
    the final refit. Check: n_fits == 60.'
  practice: 'On the loan data training split (test_size=0.25, random_state=0, stratify=y), run GridSearchCV on Pipeline(StandardScaler,
    LogisticRegression) with C in [0.01, 0.1, 1, 10], StratifiedKFold(5, shuffle=True, random_state=0), scoring=''f1''.
    Check: best_params_ and best_score_ equal the reference (best_score_ within 1e-9; reference run C=1, about 0.56).'
  challenge: 'Fit the pipeline with class_weight=None and ''balanced''; evaluate both once on the test set; store
    minority recall and F1. Check: values equal the reference within 1e-9, balanced recall > unweighted recall,
    and a one-word answer names which model to deploy if missing a defaulter is the costliest error (''balanced'').'
quiz_focus:
- 'Predict the number of fits: 2 x 3 grid, cv=4 (predict-output, executed) -- objective 1'
- Where must StandardScaler sit during a grid search? (single-choice; leakage) -- objective 1
- Which scoring choice suits a 5% positive class? (single-choice) -- objective 2
- What does class_weight='balanced' usually do to recall and precision? (single-choice) -- objective 2
- 'best_score_ is 0.91 and the test score is 0.88: is something wrong? (single-choice; optimism of selection) --
  objective 3'
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - pandas
  - matplotlib
  - scikit-learn
  colab_primer: false
  estimated_runtime_seconds: 45
accessibility:
- Search results are printed as a sorted table (cv_results_) with text explanations; heat maps of the grid also
  print values in cells.
- Precision-recall curves are described in text; the chosen point is labelled.
- No information is carried by colour alone.
- Reading works on a phone; running needs Colab or local Python (D-053).
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M05-L04 Hyperparameter tuning and class imbalance

## Summary
The learner tunes models systematically without leaking test data and handles the common case of a rare target class. It completes the supervised part of M05 and prepares for project work.

## Learner profile and prerequisites
- Knows cross-validation (M05-L01), forests and boosting (M05-L02, M05-L03), and precision/recall/F1 (M04-L07, via the chain).
- Imbalanced-learn (SMOTE) is not installed or required; oversampling is described, with its leakage trap, but not used.

## Learning objectives
1. Leak-free search over a Pipeline. Evidence: warm-up, practice; quiz q1, q2.
2. Imbalance tools and metrics. Evidence: challenge; quiz q3, q4.
3. Honest final report. Evidence: challenge (test used once); quiz q5.

## Context examples
- **Primary (India):** imbalanced synthetic loan default.
- **Alternatives (global):** card-fraud story on the same generator; breast cancer as a balanced comparison.

## Teaching sequence
1. **Hook (5 min):** a tuned model with 95% accuracy that never flags a defaulter.
2. **Intuition (15 min):** hyperparameters vs learned parameters; search as "many experiments, judged by CV"; class weights as "a missed defaulter costs more".
3. **Worked example (30 min):** GridSearchCV over a Pipeline; RandomizedSearchCV on a forest; scoring choices; class_weight; threshold tuning recap.
4. **Formal detail (15 min):** n_fits arithmetic; nested-CV idea in words; average precision vs ROC-AUC on imbalanced data.
5. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter (6 items). The lesson's "Common mistakes" section takes the first five; oversampling leakage is a short note.

## Exercise plan
- **Warm-up:** count fits (objective 1).
- **Practice:** grid search with F1 scoring (objectives 1, 2).
- **Challenge:** class weights, single test evaluation and a decision (objectives 2, 3).
All splitters stratified with random_state=0.

## Quiz plan
Five questions: two each for objectives 1 and 2, one for objective 3. q1 is predict-output and executed.

## Notebook plan
- numpy, pandas, matplotlib, scikit-learn.
- Cells: data and baseline, grid search, randomized search, imbalance tools, threshold, final test, exercises, quiz, summary.
- About 45 s on CPU; randomized search limited to n_iter=10 on a small forest.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-GRID-SEARCH -- User Guide 3.2 Tuning the hyper-parameters of an estimator | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-MODEL-EVALUATION -- User Guide 3.4 Metrics and scoring | public documentation | expected BSD-3-Clause (unverified) | link |
Data: synthetic (generated); load_breast_cancer bundled, data licence unverified.

## Accessibility and low-bandwidth
See the front matter.

## Risks and open questions
1. SMOTE needs the imbalanced-learn package; kept out to limit dependencies. Confirm.
2. The lesson is at the 90-minute limit; nested CV stays a described idea. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
