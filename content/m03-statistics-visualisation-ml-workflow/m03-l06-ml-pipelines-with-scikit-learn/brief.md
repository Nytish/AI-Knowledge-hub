---
lesson_id: M03-L06
title: ML pipelines with scikit-learn
module: M03
brief_status: approved
outcomes: [OUT-M03-04, OUT-M03-07]
objectives:
  - "You will be able to describe the steps of an end-to-end ML workflow (question, data, split, preprocess, train, evaluate, final test) and map each step to code."
  - "You will be able to build a scikit-learn Pipeline that combines a ColumnTransformer (imputation, scaling for numeric columns, one-hot encoding for categorical columns) with a model, and fit and score it on training and test data."
  - "You will be able to evaluate a pipeline with cross_val_score on the training data and explain why the pipeline prevents preprocessing leakage across folds."
prerequisites: [M03-L05]
recommended: []
duration_minutes: 85
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: "Predicting whether a parcel will be delivered late from distance in km, weight, destination city, courier type and order day, where some weights are missing."
  alternatives:
    - region: global
      description: "Predicting whether a bike-share trip will be longer than 30 minutes from start hour, weather type, temperature and member type."
    - region: global
      description: "A kitchen production line: each station does one step in order, and the same line is used for every dish, like a pipeline applied to training and new data alike."
datasets:
  - name: "Synthetic parcel deliveries (1 500 rows)"
    source: "Generated in the notebook with np.random.default_rng(88): distance, weight (5 percent set missing), invented city labels, courier type and weekday; late = logistic function of distance, courier and weekday plus noise; invented values"
    license_status: synthetic-original
  - name: "Synthetic bike-share trips (800 rows)"
    source: "Generated in the notebook with np.random.default_rng(89); invented values"
    license_status: synthetic-original
resources_to_verify: [RES-SKLEARN-COMPOSE, RES-SKLEARN-PITFALLS, RES-SKLEARN-CROSS-VALIDATION]
misconceptions:
  - "Preprocessing the training data by hand and forgetting to apply exactly the same steps to new data; a Pipeline applies them identically every time."
  - "Scaling the whole training set before cross-validation; each fold's validation part then leaks into preprocessing. Passing the whole Pipeline to cross_val_score avoids this."
  - "Calling pipeline.fit on the test set or using the test score to tune; the test set is used once at the end."
  - "Expecting OneHotEncoder to cope with a new city in the test data by default; handle_unknown='ignore' is needed."
  - "Reading a single cross-validation score as exact; the spread across folds (mean plus or minus standard deviation) shows how stable it is."
exercise_plan:
  warm-up: "Match the seven workflow steps to seven given code snippets by building workflow = a list of (step_name, snippet_id) in the right order. Check: the order equals the reference. (Objective 1)"
  practice: "Build preprocess = ColumnTransformer with SimpleImputer(median) + StandardScaler for numeric columns and OneHotEncoder(handle_unknown='ignore') for categorical columns, then model = Pipeline([('preprocess', preprocess), ('clf', LogisticRegression(max_iter=1000))]). Fit on the training set. Check: isinstance(model, Pipeline), list(model.named_steps) == ['preprocess', 'clf'], model.predict(X_test).shape == (len(X_test),), and the test accuracy equals the reference value to 3 decimals. (Objective 2)"
  challenge: "Run cross_val_score(model, X_train, y_train, cv=5) and store cv_mean and cv_std; then rewrite the given leaky snippet (scaler fitted before cross-validation) so that all preprocessing is inside the pipeline. Check: scores.shape == (5,), cv_mean and cv_std match the reference to 3 decimals, and the rewritten object passed to cross_val_score is a Pipeline whose first step is the ColumnTransformer. (Objective 3)"
quiz_focus:
  - "Put the workflow steps in order: split, final test, train, preprocess, define question (ordering) -- objective 1"
  - "Which object applies different preprocessing to numeric and categorical columns? (single-choice; ColumnTransformer) -- objective 2"
  - "Predict the output of list(pipe.named_steps) for a two-step Pipeline (predict-output, executed by the validator) -- objective 2"
  - "Why pass the whole pipeline to cross_val_score instead of pre-scaled data? (single-choice; leakage across folds) -- objective 3"
  - "cv scores 0.81, 0.79, 0.83, 0.80, 0.82: what is a fair summary? (single-choice; mean and spread) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas, scikit-learn]
  colab_primer: false
  estimated_runtime_seconds: 40
accessibility:
  - "The workflow diagram and the pipeline diagram (ColumnTransformer branches joining into a model) each have a full text description; the pipeline structure is also printed as text."
  - "No plots are required; scores are printed as text with an explanation, so no information depends on colour."
  - "Code is always text; long pipeline definitions are split one step per line for screen readers and narrow screens."
  - "Readable on a phone; running the notebook is easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M03-L06 ML pipelines with scikit-learn

## Summary
After this lesson a learner can describe the full ML workflow and build a scikit-learn Pipeline that preprocesses mixed columns and trains a model in one object, evaluated honestly with cross-validation. It follows splits and leakage (M03-L05) because pipelines are the standard fix for preprocessing leakage, and it is the template every model lesson in M04 reuses.

## Learner profile and prerequisites
- Arrives knowing scaling and one-hot encoding (M03-L04), train/validation/test splits, train-only fitting and leakage (M03-L05), and missing values (M02-L03).
- Has used `LogisticRegression` as a black box in M03-L05; it stays a black box here.
- Must not assume: hyperparameter search (`GridSearchCV` is mentioned as next step, not taught) or metrics beyond accuracy.

## Learning objectives
1. Describe the workflow and map steps to code. Evidence: warm-up; quiz q1.
2. Build, fit and score a Pipeline with a ColumnTransformer. Evidence: practice; quiz q2, q3.
3. Cross-validate the pipeline and explain how it prevents leakage. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** late parcel deliveries with mixed numeric and categorical columns and missing weights; synthetic.
- **Alternative (global):** long bike-share trips (an extra end-of-lesson exercise idea for self-study, not checked).
- **Alternative (global):** a kitchen production line as the analogy for a pipeline.

## Teaching sequence
1. **Hook (5 min):** the hand-written preprocessing from M03-L04/L05 is copied three times; one change is forgotten on the test data.
2. **Workflow (10 min):** seven steps diagram with text description.
3. **Worked example (25 min):** `ColumnTransformer` with numeric and categorical branches; `Pipeline`; `fit`, `predict`, `score`; `named_steps`; printing the pipeline as text.
4. **Cross-validation (15 min):** k folds in words and a printed fold table; `cross_val_score` with the pipeline; mean and spread; test set used once at the end.
5. **Practice and quiz (30 min).**

## Common misconceptions
See the front matter. The leaky-cross-validation pattern is shown running next to the pipeline version, with both outputs printed.

## Exercise plan
- **Warm-up (obj. 1):** order workflow steps against code snippets; check the order.
- **Practice (obj. 2):** build and fit the full pipeline; check type, step names, prediction shape and test accuracy.
- **Challenge (obj. 3):** cross-validate and rewrite a leaky snippet; check score shape, mean/std and pipeline structure.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q1), objective 2 (q2, q3), objective 3 (q4, q5). q3 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas`, `scikit-learn` (all preinstalled in Colab); no downloads.
- First code cell builds both datasets (generators in `datasets`) and splits the parcel data once (80/20, `random_state=0`, stratified).
- Cells: setup, workflow, worked pipeline, cross-validation, leaky versus safe comparison, three exercise pairs, quiz, summary. Runtime under 40 s (5-fold CV on 1 200 rows is fast on CPU).

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-SKLEARN-COMPOSE -- scikit-learn: Pipelines and composite estimators (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-SKLEARN-PITFALLS -- scikit-learn: Common pitfalls and recommended practices (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-SKLEARN-CROSS-VALIDATION -- scikit-learn: Cross-validation (proposed) | public documentation | BSD-3-Clause expected | link |

Datasets are synthetic and generated in the notebook. All resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. Two small SVG diagrams; no plots or video.

## Risks and open questions
1. Exact-accuracy checks (3 decimals) depend on scikit-learn's solver being deterministic for a fixed seed; if Colab's version differs, checks fall back to a range. Confirm before drafting.
2. The catalogue's RES-SKLEARN-DOCS (User Guide index) is not listed because the three specific pages fit better; confirm.
3. A bundled dataset (e.g. `load_wine`) was considered but not used: its data licence is unverified in the catalogue (RES-SKLEARN-TOY-DATASETS).

## Owner approval
Pending.
