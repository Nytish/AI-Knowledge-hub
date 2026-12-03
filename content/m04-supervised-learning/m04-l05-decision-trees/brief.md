---
lesson_id: M04-L05
title: Decision trees
module: M04
brief_status: approved
outcomes:
- OUT-M04-03
objectives:
- You will be able to trace a prediction through a printed decision tree by following its if/else questions from
  the root to a leaf.
- You will be able to compute the Gini impurity of a node from class counts and explain how a tree chooses the split
  that lowers impurity most.
- You will be able to limit overfitting with max_depth or min_samples_leaf, choosing the setting on a validation
  split by comparing training and validation accuracy.
prerequisites:
- M04-L04
recommended: []
duration_minutes: 80
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: 'A loan officer''s checklist turned into a tree: ''missed EMIs > 2? then income < 4 lakh?'' on
      the synthetic loan-default data from M04-L04.'
  alternatives:
  - region: global
    description: Classifying iris flowers from petal and sepal measurements (bundled iris data), small enough to
      print the whole tree.
  - region: global
    description: Tumour classification on bundled breast-cancer data to show a deep tree memorising its training
      set.
datasets:
- name: Synthetic loan default (as in M04-L04)
  source: Generated in the notebook with numpy.random.default_rng(0).
  license_status: synthetic-original
- name: load_iris (bundled with scikit-learn, 150 rows x 4 features, 3 classes)
  source: sklearn.datasets.load_iris(); installed with scikit-learn, no download; origin described in its DESCR.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
- name: load_breast_cancer (bundled with scikit-learn)
  source: sklearn.datasets.load_breast_cancer(); copy of the UCI Breast Cancer Wisconsin (Diagnostic) data per DESCR.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
resources_to_verify:
- RES-SKLEARN-TREES
- RES-SKLEARN-EX-TREE-STRUCTURE
misconceptions:
- 'Taking 100% training accuracy as a great model; an unlimited tree memorises the training set (reference run:
  train 1.0, test about 0.90).'
- Choosing max_depth by looking at test accuracy, which leaks the test set into model choice; use a validation split.
- Thinking trees need feature scaling like KNN or logistic regression; splits compare one feature to a threshold,
  so scale does not matter.
- Reading the first split as 'the only important feature'.
- Believing a tree's structure is stable; small data changes can produce a very different tree.
exercise_plan:
  warm-up: 'Write gini(counts). Check: gini([50, 50]) == 0.5, gini([100, 0]) == 0, gini([2, 6]) == 0.375, each within
    1e-12.'
  practice: 'Fit DecisionTreeClassifier(max_depth=2, random_state=0) on all of iris and print export_text. Store
    the root feature name and the predicted class for a given flower. Check: root_feature == ''petal width (cm)''
    (reference run) and the prediction equals model.predict.'
  challenge: 'On load_breast_cancer, hold out a test set, split the rest into train/validation (random_state=0),
    try max_depth 1-10 and None, pick the depth with the best validation accuracy. Check: unlimited-depth training
    accuracy == 1.0, chosen depth equals the reference, and the test set is used once only (checked by a call counter
    wrapper).'
quiz_focus:
- Follow a printed 2-level tree for a given borrower and give the leaf's prediction (single-choice) -- objective
  1
- Predict the output of gini([3, 1]) (predict-output, executed) -- objective 2
- 'Which split is better: one producing pure leaves or one producing 50/50 leaves? (single-choice) -- objective
  2'
- 'Train 1.00, validation 0.88 at depth None vs 0.95/0.93 at depth 4: which to choose and why (single-choice) --
  objective 3'
- 'True/false: decision trees need standardised features -- objective 3'
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - pandas
  - matplotlib
  - scikit-learn
  colab_primer: false
  estimated_runtime_seconds: 20
accessibility:
- Tree diagrams (plot_tree) are always paired with the text version from export_text, which a screen reader can
  read.
- The depth-vs-accuracy chart uses solid vs dashed lines and labels; values are printed as a table.
- Gini is introduced in words ('how mixed is this group?') before the formula.
- Reading works on a phone; running needs Colab or local Python (D-053).
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M04-L05 Decision trees

## Summary
The learner meets a non-linear classifier that reads like a checklist and learns the overfitting problem in its clearest form. Trees are the building blocks of random forests (M05-L02) and boosting (M05-L03).

## Learner profile and prerequisites
- Knows classification, probabilities and thresholds from logistic regression (M04-L04), and train/validation/test splits (M03-L05).
- Has not met cross-validation (M05-L01); a single validation split is used.

## Learning objectives
1. Trace a prediction. Evidence: practice; quiz q1.
2. Gini and split choice. Evidence: warm-up; quiz q2, q3.
3. Control depth with validation. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** loan-officer checklist on synthetic loan data.
- **Alternatives (global):** iris (tiny, printable tree) and breast cancer (overfitting demo).

## Teaching sequence
1. **Hook (5 min):** a lender's paper checklist is already a tree.
2. **Intuition (15 min):** "20 questions" game; a good question makes the groups less mixed; Gini by counting.
3. **Worked example (20 min):** fit on loan data, export_text and plot_tree, trace two borrowers by hand.
4. **Formal detail (10 min):** Gini formula, weighted impurity decrease, depth and leaf-size controls, train vs validation curve.
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. The overfitting and no-scaling-needed points get notebook demos.

## Exercise plan
- **Warm-up:** Gini function (objective 2).
- **Practice:** read a printed iris tree (objective 1).
- **Challenge:** depth selection on validation, test used once (objective 3).
random_state=0 for trees and splits.

## Quiz plan
Five questions: one for objective 1, two each for objectives 2 and 3. q2 is predict-output and executed.

## Notebook plan
- numpy, pandas, matplotlib, scikit-learn; bundled data only.
- Cells: loan data, tree fit, text and plot views, Gini demo, depth sweep, exercises, quiz, summary.
- About 20 s on CPU.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-TREES -- User Guide 1.10 Decision Trees | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-EX-TREE-STRUCTURE -- example "Understanding the decision tree structure" | public documentation | expected BSD-3-Clause (unverified) | link |
Data: synthetic (original); iris and breast cancer bundled, data licence unverified (RES-SKLEARN-TOY-DATASETS).

## Accessibility and low-bandwidth
See the front matter. plot_tree images are kept small (depth 2-3 only); deeper trees are shown as text.

## Risks and open questions
1. Entropy/information gain is mentioned as an alternative criterion but not computed. Confirm.
2. Regression trees are shown in one short cell only. Confirm scope.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
