---
lesson_id: M04-L04
title: Logistic regression
module: M04
brief_status: approved
outcomes:
- OUT-M04-03
objectives:
- You will be able to explain how the sigmoid turns a linear score into a probability between 0 and 1 and compute
  it by hand for a given score.
- You will be able to fit a LogisticRegression classifier inside a scaling Pipeline and obtain predicted probabilities
  with predict_proba and class labels with predict.
- You will be able to change the decision threshold, count how many positive cases are caught and falsely flagged,
  and interpret the sign of a coefficient.
prerequisites:
- M04-L03
- M00-L04
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: 'Loan default: predicting whether a borrower misses repayment, from annual income (lakh rupees),
      loan amount (lakh rupees) and number of missed EMIs last year (synthetic borrowers).'
  alternatives:
  - region: global
    description: Classifying breast tumour measurements as malignant or benign (scikit-learn's bundled Wisconsin
      diagnostic data).
  - region: global
    description: Email spam filtering as a probability, used only as a quick illustration of thresholds.
datasets:
- name: Synthetic loan default (income_lakh, loan_lakh, missed_emis, default)
  source: Generated in the notebook with numpy.random.default_rng(0) from a known logistic model, about 15% defaults.
  license_status: synthetic-original
- name: load_breast_cancer (bundled with scikit-learn, 569 rows x 30 features; 212 malignant, 357 benign)
  source: sklearn.datasets.load_breast_cancer(); installed with scikit-learn, no download; DESCR states it is a
    copy of the UCI Breast Cancer Wisconsin (Diagnostic) data.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
resources_to_verify:
- RES-SKLEARN-LINEAR-MODELS
- RES-SKLEARN-LOGREG-API
misconceptions:
- Thinking logistic regression is a regression method that outputs a number to round; it is a classifier that outputs
  probabilities.
- Treating 0.5 as a fixed law; the threshold is a choice that trades missed defaulters against false alarms.
- Reading a predicted probability of 0.8 as 'certainly defaults'; it means about 8 in 10 similar borrowers would
  default if the model is well calibrated.
- 'Forgetting which class is ''positive'': in load_breast_cancer target 1 means benign, not malignant.'
- Reading coefficient size without scaling; only on standardised features can sizes be roughly compared.
exercise_plan:
  warm-up: 'Write sigmoid(z) with numpy. Check: sigmoid(0) == 0.5, sigmoid(np.array([-2, 2])).sum() == 1 within
    1e-12, and all outputs lie strictly between 0 and 1 for z in [-30, 30].'
  practice: 'Fit Pipeline(StandardScaler, LogisticRegression) on load_breast_cancer (test_size=0.25, random_state=0,
    stratify=y). Check: test accuracy >= 0.95 (reference run about 0.958) and every predict_proba row sums to 1
    within 1e-9.'
  challenge: 'On the synthetic loan data, count defaulters caught and non-defaulters flagged at thresholds 0.5 and
    0.3. Check: counts equal the reference exactly and caught at 0.3 >= caught at 0.5; the sign of the missed_emis
    coefficient is positive.'
quiz_focus:
- Predict sigmoid(0) (predict-output, executed) -- objective 1
- 'A score of +3 vs -3: which borrower has the higher default probability? (single-choice) -- objective 1'
- 'Which method returns probabilities: predict or predict_proba? (single-choice) -- objective 2'
- 'Lowering the threshold from 0.5 to 0.3: what happens to caught defaulters and false alarms? (single-choice) --
  objective 3'
- In load_breast_cancer, what does target 1 mean? (single-choice; positive-class misconception) -- objective 3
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
- The sigmoid curve and the probability histogram have text descriptions; key values (sigmoid of -2, 0, 2) are printed
  in a table.
- Classes are shown with different marker shapes as well as colours; the threshold line is dashed and labelled.
- The sigmoid formula is first described in words ('squashes any number into 0 to 1').
- Reading works on a phone; running needs Colab or local Python (D-053).
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M04-L04 Logistic regression

## Summary
The learner builds their first classifier: a linear score passed through the sigmoid to give a probability, then a threshold to give a yes/no. It follows gradient descent because the model is trained by minimising log loss with the same downhill idea.

## Learner profile and prerequisites
- Knows gradient descent (M04-L03), linear models (M04-L01/L02) and probability as a number between 0 and 1 (M00-L04).
- Has not met confusion matrices, precision or recall (M04-L07); the lesson only counts "caught" and "falsely flagged" cases.

## Learning objectives
1. Sigmoid from score to probability. Evidence: warm-up; quiz q1, q2.
2. Fit and use predict_proba/predict in a Pipeline. Evidence: practice; quiz q3.
3. Thresholds and coefficient signs. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** synthetic loan default with income, loan size and missed EMIs (EMI defined on first use).
- **Alternative (global):** bundled breast-cancer data for the practice exercise.
- **Alternative (global):** spam filtering, one paragraph on thresholds.

## Teaching sequence
1. **Hook (5 min):** a lender wants a risk score, not just yes/no.
2. **Intuition (15 min):** why a straight line fails for 0/1 targets; the S-curve squashes scores; probability then threshold.
3. **Worked example (25 min):** fit on loan data; predict_proba; histogram of probabilities per class; coefficients and their signs.
4. **Formal detail (10 min):** p = sigmoid(w.x + b); log loss in words ("big penalty for confident wrong answers"), minimised by gradient descent (link to M04-L03).
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. The positive-class trap is shown with load_breast_cancer target_names.

## Exercise plan
- **Warm-up:** sigmoid implementation (objective 1).
- **Practice:** Pipeline fit and probabilities (objective 2).
- **Challenge:** threshold counts and coefficient sign (objective 3).
All splits stratified with random_state=0.

## Quiz plan
Five questions: two each for objectives 1 and 3, one for objective 2. q1 is predict-output and executed. Probes threshold and positive-class misconceptions.

## Notebook plan
- numpy, pandas, matplotlib, scikit-learn; bundled data only.
- Cells: data generator, sigmoid demo, fit, probabilities, thresholds, exercises, quiz, summary.
- About 20 s on CPU.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-LINEAR-MODELS -- User Guide 1.1 Linear Models (logistic regression section) | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-LOGREG-API -- LogisticRegression API reference | public documentation | expected BSD-3-Clause (unverified) | link |
Data: synthetic (original); load_breast_cancer bundled, data licence unverified (RES-SKLEARN-TOY-DATASETS).

## Accessibility and low-bandwidth
See the front matter. Medical data is used as numbers only, with a sentence that the model is a teaching example and not medical advice.

## Risks and open questions
1. Using medical data in an example: acceptable as a classic bundled dataset with a disclaimer? Confirm.
2. Regularisation (parameter C) is mentioned only as "LogisticRegression shrinks weights by default"; tuning comes in M05-L04. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
