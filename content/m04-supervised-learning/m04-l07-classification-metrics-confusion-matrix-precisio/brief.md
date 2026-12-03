---
lesson_id: M04-L07
title: 'Classification metrics: confusion matrix, precision, recall, F1'
module: M04
brief_status: approved
outcomes:
- OUT-M04-04
objectives:
- You will be able to build a confusion matrix and compute precision, recall and F1 by hand from its four counts.
- You will be able to show with a majority-class baseline why accuracy misleads on imbalanced data and report recall
  for the rare class instead.
- You will be able to choose between precision and recall for a given scenario and find a decision threshold that
  meets a recall target on validation data.
prerequisites:
- M04-L04
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: 'Flagging loan defaulters when only about 5 in 100 borrowers default (synthetic, imbalanced): missing
      a defaulter is costly, but so is refusing good borrowers.'
  alternatives:
  - region: global
    description: Screening tumour measurements (bundled breast-cancer data) where missing a malignant case is worse
      than a false alarm.
  - region: global
    description: A spam filter where a false positive (a real email in spam) annoys users more than a missed spam.
datasets:
- name: Imbalanced synthetic loan default (make_classification, n_samples=2000, weights=[0.95], random_state=0)
  source: Generated in the notebook by sklearn.datasets.make_classification; about 5% positive class (110 of 2000
    in the reference run).
  license_status: synthetic-original
- name: load_breast_cancer (bundled with scikit-learn)
  source: sklearn.datasets.load_breast_cancer(); copy of the UCI Breast Cancer Wisconsin (Diagnostic) data per DESCR.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
resources_to_verify:
- RES-SKLEARN-MODEL-EVALUATION
- RES-SKLEARN-EX-CONFUSION-MATRIX
misconceptions:
- 'Trusting accuracy on imbalanced data: predicting ''no default'' for everyone scores about 0.945 in the reference
  run and catches nobody.'
- Mixing up precision ('of those flagged, how many were right') and recall ('of the real positives, how many were
  found').
- 'Forgetting which label is positive: sklearn''s default pos_label is 1, and in load_breast_cancer 1 means benign.'
- Reading the confusion matrix with rows and columns swapped; in sklearn rows are true labels, columns are predictions.
- Choosing the threshold on the test set, which makes the reported test score optimistic.
exercise_plan:
  warm-up: 'From TP=40, FP=10, FN=20, TN=930 compute precision, recall and F1 with plain Python. Check: precision
    == 0.8, recall == 40/60 and F1 equals the harmonic mean, each within 1e-12.'
  practice: 'On the imbalanced loan data (test_size=0.3, random_state=0, stratify=y) fit DummyClassifier(''most_frequent'')
    and LogisticRegression; store accuracy and minority-class recall for each. Check: dummy recall == 0, dummy accuracy
    > 0.9, and logistic recall > dummy recall (values equal the reference within 1e-9).'
  challenge: 'Split train into train/validation (random_state=0), and return the highest threshold from np.linspace(0.05,
    0.95, 19) that gives validation recall >= 0.8, plus precision at that threshold. Check: both equal the reference
    within 1e-9; the test set is not used.'
quiz_focus:
- Predict the output of confusion_matrix([1,0,1,1],[1,0,0,1]) (predict-output, executed) -- objective 1
- Precision vs recall definitions in plain words (single-choice) -- objective 1
- A model has 95% accuracy on data with 5% defaulters; what can you conclude? (single-choice) -- objective 2
- 'Cancer screening: which metric to prioritise and why (single-choice) -- objective 3'
- Lowering the threshold usually raises which metric and lowers which? (single-choice) -- objective 3
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - matplotlib
  - scikit-learn
  colab_primer: false
  estimated_runtime_seconds: 20
accessibility:
- Confusion matrices are printed as labelled text tables as well as ConfusionMatrixDisplay heat maps, with counts
  written in each cell.
- The precision-recall curve has a text description; the chosen threshold is marked with a labelled point, not colour
  alone.
- Each metric is defined in a plain sentence before its formula.
- Reading works on a phone; running needs Colab or local Python (D-053).
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M04-L07 Classification metrics: confusion matrix, precision, recall, F1

## Summary
The learner learns to judge classifiers honestly, especially when the interesting class is rare. It closes M04 and is the prerequisite for model selection and imbalance handling in M05.

## Learner profile and prerequisites
- Knows logistic regression, predict_proba and thresholds (M04-L04); knows train/validation/test splits (M03-L05).
- Has not necessarily done trees or KNN (only M04-L04 is required); all examples use logistic regression.

## Learning objectives
1. Confusion matrix, precision, recall, F1. Evidence: warm-up; quiz q1, q2.
2. Accuracy trap with a baseline. Evidence: practice; quiz q3.
3. Metric and threshold choice. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** imbalanced synthetic loan default.
- **Alternatives (global):** tumour screening and spam filtering show opposite cost trade-offs.

## Teaching sequence
1. **Hook (5 min):** "a 95% accurate model that never finds a defaulter".
2. **Intuition (15 min):** four boxes (caught, false alarm, missed, correctly cleared) drawn from a story with 100 borrowers.
3. **Worked example (25 min):** dummy vs logistic; confusion matrices; classification_report; threshold sweep and precision-recall curve.
4. **Formal detail (10 min):** formulas, F1 as harmonic mean, pos_label, sklearn row/column convention.
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. Each one has a short "spot the error" cell.

## Exercise plan
- **Warm-up:** metrics from counts (objective 1).
- **Practice:** dummy vs logistic on imbalanced data (objective 2).
- **Challenge:** threshold meeting a recall target on validation (objective 3).
Reference run on the practice split: dummy accuracy 0.945, recall 0.0; logistic accuracy about 0.99, recall about 0.88.

## Quiz plan
Five questions: two for objective 1, one for objective 2, two for objective 3. q1 is predict-output and executed.

## Notebook plan
- numpy, matplotlib, scikit-learn; generated and bundled data only.
- Cells: data, baseline, logistic, confusion matrix, report, threshold sweep, PR curve, exercises, quiz, summary.
- About 20 s on CPU.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-MODEL-EVALUATION -- User Guide 3.4 Metrics and scoring | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-EX-CONFUSION-MATRIX -- example "Evaluate the performance of a classifier with Confusion Matrix" | public documentation | expected BSD-3-Clause (unverified) | link |
Data: synthetic (generated); load_breast_cancer bundled, data licence unverified (RES-SKLEARN-TOY-DATASETS).

## Accessibility and low-bandwidth
See the front matter. Heat maps always carry printed numbers.

## Risks and open questions
1. ROC-AUC is mentioned briefly and compared with PR-AUC in M05-L04. Confirm.
2. The title in the manifest folder path is truncated ("precisio"); the brief keeps the manifest path exactly.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
