---
project_id: PRJ-M04
tier: portfolio
title: House-price or loan-default model
prerequisites:
- M04-L01
- M04-L02
- M04-L03
- M04-L04
- M04-L05
- M04-L06
- M04-L07
- M03-L07
estimated_hours: 10
datasets:
- name: Made-up loan applications (3000 rows, generated in the notebook with a fixed seed)
  source: original; every number invented
  license_status: synthetic-original
public_demo: optional
approval:
  approved_by: null
  approved_on: null
---

# Project: House-price or loan-default model

## Goal
Build a supervised model for a realistic business question and defend every choice you make: frame the task, find columns that must not be used, split before you touch anything, beat a baseline with models that cannot leak, pick a decision rule that reflects the cost of mistakes, and check who the model works worse for. The scenario in the starter is **loan default** (classification). The notebook checks and the worked reference cover this path only. A **house-price** version (regression) is allowed as a clearly labelled alternative; see "House-price alternative" below. This is a portfolio project: the notebook gives a scaffold, but you make the decisions.

**Tools.** Everything is taught in the lessons before it (Pipelines and cross-validation from M03-L06; logistic regression, decision trees, precision, recall and thresholds from M04) except two small tools, `cross_val_predict` and average precision. The starter introduces each with a worked example and a link to the official documentation.

## What you will hand in
- Your notebook, with every milestone check showing `Correct!` (the checks cover basics only).
- A one-page README or text cells: task and user, columns excluded and why, baseline, models compared, metric in plain words, the single test result, the group comparison, limits.
- A model card (the starter makes you write one as a dictionary).
- A public demo is optional: you may keep everything private and self-assess with the rubric.

## Data
A seeded generator in the notebook makes 3000 made-up loan applications (age, income, loan amount, term, years of credit history, missed payments, employment type, region), with some missing values and an overall default rate of roughly one in six. Two columns must not be used: `loan_id` (an identifier that carries no information about a new borrower) and `collections_calls` (recorded only after a borrower stops paying, so it would not exist when a loan is approved). Origin: original, generated in the notebook, no download, released with the project's text licence (CC BY-SA 4.0). Nobody in the data is real, and the numbers say nothing about real lending. Do not replace it with downloaded personal or financial data.

## Steps
1. **Frame and audit.** Write the task as one sentence; decide which columns would not be known at decision time and remove them.
2. **Split first.** Stratified 25 % test set with a fixed seed; do not look at it until step 5.
3. **Baseline.** A model that ignores the features, scored with 5-fold cross-validation using average precision (accuracy is misleading when only about one loan in six defaults).
4. **Compare models without leakage.** At least a logistic regression and a decision tree, each in a Pipeline with its own preprocessing; compare by cross-validation on the training rows and choose.
5. **One test run and a decision rule.** Test average precision once. Choose a threshold from out-of-fold training predictions (not from predictions on rows the model was trained on), given that a missed default costs about five times a needless review; report recall and precision at that threshold.
6. **Errors, groups and the model card.** Compare recall across regions and age bands, and count how many defaulted loans each group recall rests on (in the made-up test set, 26 to 45 per group); write what you would check before any real use.

## How it is assessed
See `rubric.yaml` (same folder): five criteria scored 0 to 3, 15 points in all, 9 or more passes. Self-assessment or optional peer review in GitHub Discussions. Open the starter in Colab: <https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/projects/PRJ-M04/starter.ipynb> (free; Colab needs a Google account, the local Jupyter path needs none; `OWNER` is a placeholder until the repository exists). A complete reference solution, `reference-solution.ipynb`, sits in the same folder; look at it after you have tried each milestone.

## House-price alternative (not covered by the notebook checks)
You may build a regression version instead (a seeded made-up housing table with an obvious leak such as a "final sale price" column). The same rubric applies, with these differences:
- **Milestones 1 and 2** are unchanged (audit for leaks, split first).
- **Milestone 3:** the baseline is a `DummyRegressor` that predicts the median, scored with mean absolute error (MAE) by cross-validation, not average precision.
- **Milestone 4:** compare for example a linear regression and a decision tree regressor by cross-validated MAE.
- **Milestone 5:** there is no probability threshold; report the test MAE once, in plain units. Where the rubric says threshold, recall or precision, show instead how a typical error would cost the user.
- **Milestone 6:** compare MAE across groups (for example regions or price bands) instead of recall, and say how many houses each group has.
The notebook checks (`Correct!`) cannot test this path: you judge your own work against `rubric.yaml`, and the checks in the starter will not accept regression answers.

## Privacy
Do not publish personal data. Public portfolios are optional; a private README plus screenshots is a valid alternative. If you adapt the project to real lending or housing data, you take on privacy, legal and fairness duties that this course does not cover; use only data you are allowed to use and never publish rows about identifiable people.

## Stretch goals
- Add a calibration check: are predicted probabilities close to observed default rates?
- Also build the house-price version and compare how the metric, baseline and error analysis change.
- Repeat the split with five different seeds and report how much the test result moves.
- Add a feature that is not leaky but is tricky (for example a ratio) and test whether it helps in cross-validation.
