---
lesson_id: M05-L02
title: Random forests
module: M05
brief_status: approved
outcomes:
- OUT-M05-02
objectives:
- You will be able to explain how bagging (bootstrap samples) and random feature choice at each split make many
  different trees whose averaged vote has lower variance.
- You will be able to train a RandomForestClassifier and compare it with a single decision tree using the same stratified
  cross-validation splits.
- You will be able to compute permutation importance on held-out data and explain why impurity-based importance
  can mislead.
prerequisites:
- M05-L01
- M04-L05
recommended: []
duration_minutes: 70
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: Classifying tumour measurements (bundled breast-cancer data) where one deep tree is unstable but
      a forest is reliable.
  alternatives:
  - region: india
    description: Predicting crop yield from rainfall, fertiliser and temperature (synthetic), with an extra random
      'plot ID noise' column to test feature-importance methods.
  - region: global
    description: 'Asking many people to guess the number of sweets in a jar: the average guess beats most individuals
      (wisdom of crowds).'
datasets:
- name: load_breast_cancer (bundled with scikit-learn)
  source: sklearn.datasets.load_breast_cancer(); copy of the UCI Breast Cancer Wisconsin (Diagnostic) data per DESCR.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
- name: Synthetic crop yield (rainfall_mm, fertiliser_kg, temp_c, noise), 500 plots
  source: Generated in the notebook with numpy.random.default_rng(0); the noise column has no effect on yield by
    construction.
  license_status: synthetic-original
resources_to_verify:
- RES-SKLEARN-ENSEMBLE
- RES-SKLEARN-PERMUTATION-IMPORTANCE
misconceptions:
- Thinking more trees cause overfitting; adding trees mainly stabilises the average (it costs time, not accuracy).
- Believing each tree sees all rows and all features; each uses a bootstrap sample and random feature subsets at
  each split.
- 'Reading feature_importances_ as truth; impurity importance can give a pure-noise feature a non-zero share (reference
  run: about 0.02), while permutation importance on test data gives it about 0.'
- Expecting a random forest to need feature scaling.
- Treating a forest as fully interpretable like a single tree.
exercise_plan:
  warm-up: 'Draw one bootstrap sample of 1000 indices with np.random.default_rng(0).integers(0, 1000, 1000) and
    compute the fraction of unique indices. Check: equals the reference exactly and lies within 0.03 of 0.632.'
  practice: 'With StratifiedKFold(5, shuffle=True, random_state=0) on load_breast_cancer, store mean CV accuracy
    for DecisionTreeClassifier(random_state=0) and RandomForestClassifier(200, random_state=0). Check: values equal
    the reference within 1e-9 and forest > tree (reference run about 0.93 vs 0.97).'
  challenge: 'Fit RandomForestRegressor(200, random_state=0) on the synthetic crop data (test_size=0.25, random_state=0)
    and compute permutation_importance on the test set (n_repeats=10, random_state=0). Return features ranked by
    mean importance. Check: ranking[0] == ''rainfall_mm'' and ranking[-1] == ''noise'' (reference run).'
quiz_focus:
- 'Why do trees in a forest differ from each other? (multiple-choice: bootstrap rows, random features) -- objective
  1'
- Roughly what fraction of rows appears in one bootstrap sample? (single-choice) -- objective 1
- Predict the output of a majority vote over three given prediction arrays (predict-output, executed) -- objective
  2
- 'True/false: increasing n_estimators from 100 to 500 is a main cause of overfitting -- objective 2'
- 'A random ID column gets impurity importance 0.02 but permutation importance 0.00: which to trust and why (single-choice)
  -- objective 3'
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - pandas
  - matplotlib
  - scikit-learn
  colab_primer: false
  estimated_runtime_seconds: 40
accessibility:
- Importance bar charts are sorted, labelled with values and also printed as tables; text descriptions accompany
  each chart.
- The bagging diagram has a full text description (rows resampled, trees vote).
- No information is carried by colour alone.
- Reading works on a phone; running needs Colab or local Python (D-053).
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M05-L02 Random forests

## Summary
The learner turns unstable single trees into a strong, low-maintenance model by averaging many randomised trees. It is a practical default model and the comparison point for boosting (M05-L03).

## Learner profile and prerequisites
- Knows decision trees and overfitting (M04-L05) and cross-validation (M05-L01).
- Must not assume statistics beyond M00-L04 and M03-L01; the 63% bootstrap fact is shown by simulation, not proved.

## Learning objectives
1. Bagging and random features. Evidence: warm-up; quiz q1, q2.
2. Forest vs tree with the same CV. Evidence: practice; quiz q3, q4.
3. Permutation vs impurity importance. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** bundled breast-cancer data.
- **Alternative (India):** synthetic crop yield with a planted noise feature.
- **Alternative (global):** guessing sweets in a jar.

## Teaching sequence
1. **Hook (5 min):** retrain one tree on slightly different data and watch it change.
2. **Intuition (12 min):** wisdom of crowds; why averaging needs different, not identical, trees.
3. **Worked example (25 min):** bootstrap simulation; forest vs tree CV; n_estimators curve; feature importances both ways.
4. **Formal detail (8 min):** max_features, out-of-bag score in one line, regression forests.
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. The noise-feature demo addresses the importance misconception directly.

## Exercise plan
- **Warm-up:** bootstrap fraction (objective 1).
- **Practice:** CV comparison (objective 2).
- **Challenge:** permutation importance ranking (objective 3).
All random_state=0.

## Quiz plan
Five questions: two each for objectives 1 and 2, one for objective 3. q3 is predict-output and executed.

## Notebook plan
- numpy, pandas, matplotlib, scikit-learn.
- Cells: tree instability, bootstrap, forest CV, n_estimators sweep, importances, exercises, quiz, summary.
- About 40 s on CPU (forests of 200 trees; calibration of practice and challenge took a few seconds).

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-ENSEMBLE -- User Guide 1.11 Ensembles | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-PERMUTATION-IMPORTANCE -- User Guide 5.2 Permutation feature importance | public documentation | expected BSD-3-Clause (unverified) | link |
Data: load_breast_cancer bundled, data licence unverified; crop data synthetic.

## Accessibility and low-bandwidth
See the front matter. Two bar charts and one line chart.

## Risks and open questions
1. Runtime must stay well under 120 s; n_jobs is left at 1 for determinism. Confirm.
2. ExtraTrees is not covered. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
