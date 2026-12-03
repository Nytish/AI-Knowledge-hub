---
lesson_id: M04-L01
title: Linear regression
module: M04
brief_status: approved
outcomes: [OUT-M04-01]
objectives:
  - "You will be able to explain a fitted line as a model and state what its slope and intercept mean in the units of the problem."
  - "You will be able to fit a one-feature LinearRegression model with scikit-learn on a training split and read coef_ and intercept_."
  - "You will be able to make predictions, compute residuals on test data and say why predicting far outside the training range is risky."
prerequisites: [M03-L06, M00-L02]
recommended: []
duration_minutes: 60
difficulty: beginner
context_examples:
  primary:
    region: india
    description: "Flat prices in a growing city: price in lakh rupees against carpet area in square feet, for 200 synthetic flats."
  alternatives:
    - region: global
      description: "House prices against floor area in square metres; the same idea in another currency and unit."
    - region: india
      description: "Crop yield (tonnes per hectare) against fertiliser applied (kg per hectare) on synthetic farm plots."
datasets:
  - name: "Synthetic flat prices (area_sqft, price_lakh)"
    source: "Generated in the notebook with numpy.random.default_rng(0): area uniform 400-2000 sq ft, price = 15 + 0.06*area + normal noise (sd 8)."
    license_status: synthetic-original
resources_to_verify: [RES-SKLEARN-LINEAR-MODELS, RES-SKLEARN-EX-OLS-RIDGE]
misconceptions:
  - "Thinking the line passes through every point; a model summarises a trend and leaves residuals."
  - "Reading the slope without units (0.06 means 0.06 lakh = 6,000 rupees per extra square foot here, not 'six percent')."
  - "Trusting predictions far outside the training range (a 10,000 sq ft flat) because the code returns a number."
  - "Reading a strong fitted slope as proof that area causes price; regression shows association in this data."
  - "Fitting on all the data and judging the model on the same data (forgetting the train/test split from M03-L05)."
exercise_plan:
  warm-up: "Given slope=0.06 and intercept=15, compute predicted prices for areas [500, 1000, 1500] with numpy. Check: np.allclose(pred, [45, 75, 105])."
  practice: "Split the synthetic data (test_size=0.25, random_state=0), fit LinearRegression, store slope and intercept. Check: slope within 0.01 of the reference fit and within 0.01 of the generating value 0.06; intercept equals the reference fit within 1e-6."
  challenge: "Compute test residuals, return the area of the test flat with the largest absolute residual and the prediction for 1000 sq ft. Check: area equals the reference exactly; prediction equals model.predict within 1e-6."
quiz_focus:
  - "Interpret a slope of 0.06 lakh per sq ft in rupees (single-choice; units misconception) -- objective 1"
  - "What does the intercept mean, and is it meaningful for a 0 sq ft flat? (single-choice) -- objective 1"
  - "Which attribute holds the slope after fit: coef_, intercept_ or score? (single-choice) -- objective 2"
  - "Predict the output of a residual calculation y - y_pred for two given points (predict-output, executed) -- objective 3"
  - "True/false: a good fit on 400-2000 sq ft makes a 10,000 sq ft prediction reliable (extrapolation) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, matplotlib, scikit-learn]
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
  - "The scatter-plus-line chart has a text description and the fitted slope, intercept and three sample residuals are also printed as a table."
  - "No information is carried by colour alone: the line is solid, points are circles, the extrapolation zone is hatched and labelled."
  - "Reading works on a phone; running needs Colab or local Python (library lesson, D-053)."
  - "The formula y = m*x + b is first said in words and every symbol is defined on first use."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M04-L01 Linear regression

## Summary
The learner fits their first supervised model: a straight line that predicts a number from one feature. It opens M04 because every later model reuses the same fit/predict/evaluate rhythm from the M03-L06 pipelines lesson.

## Learner profile and prerequisites
- Knows the scikit-learn fit/predict API, Pipelines and train/test splits (M03-L06, M03-L05) and the equation of a line (M00-L02).
- Has not met loss functions, MSE or R-squared (M04-L02) or gradient descent (M04-L03); the lesson only says "the line is chosen to make squared errors small" and defers detail.

## Learning objectives
1. Explain slope and intercept in problem units. Evidence: warm-up; quiz q1, q2.
2. Fit and read a LinearRegression model. Evidence: practice; quiz q3.
3. Predict, compute residuals, flag extrapolation. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** synthetic flat prices in lakh rupees vs carpet area, used throughout.
- **Alternatives:** house prices in square metres (global) and crop yield vs fertiliser (India) for the quiz and an optional extra.
- All data is synthetic, generated in the notebook (D-050).

## Teaching sequence
1. **Hook (5 min):** an estate agent's rule of thumb "about 6,000 rupees per square foot plus a base price" is already a model.
2. **Intuition (10 min):** draw candidate lines by hand on the scatter plot; the "best" line has small vertical gaps (residuals). No formula yet.
3. **Worked example (20 min):** generate data, split, fit, read coef_ and intercept_, plot line and residuals.
4. **Formal detail (10 min):** y = m*x + b in symbols; ordinary least squares named as "smallest sum of squared residuals"; extrapolation and correlation-vs-causation.
5. **Practice and quiz (15 min).**

## Common misconceptions
See the front matter. The lesson's "Common mistakes" covers units, extrapolation and causation; fitting on all data is caught by the practice check (which requires the split).

## Exercise plan
- **Warm-up:** prediction from a given line with numpy (objective 1).
- **Practice:** split and fit, tolerance check on slope and intercept (objective 2).
- **Challenge:** residuals and a single prediction, exact/1e-6 checks (objective 3).
All randomness uses random_state=0 / default_rng(0); every check must fail on the starter and pass on the reference solution.

## Quiz plan
Five questions: two for objective 1, one for objective 2, two for objective 3 (see quiz_focus). q4 is predict-output and executed by the validator. Probes units, intercept meaning and extrapolation.

## Notebook plan
- Packages: numpy, matplotlib, scikit-learn (CPU). No downloads, no files, no API keys.
- Cells: setup and data generator, scatter plot, fit, residual plot, three exercise pairs, quiz in details blocks, summary.
- Estimated runtime about 15 s; outputs cleared in the committed file.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-LINEAR-MODELS -- scikit-learn User Guide 1.1 Linear Models | public documentation | expected BSD-3-Clause (unverified, proposed in WO-A3) | link |
| RES-SKLEARN-EX-OLS-RIDGE -- example "Ordinary Least Squares and Ridge Regression" | public documentation | expected BSD-3-Clause (unverified) | link |
Data: synthetic, original to this notebook.

## Accessibility and low-bandwidth
See the front matter. Two small PNG plots (target under 60 KB each); no video.

## Risks and open questions
1. The data uses lakh rupees; the lesson defines "lakh = 100,000" on first use. Confirm the unit choice for a global audience.
2. Least-squares maths is named, not derived; derivation is left to M04-L03 (gradient descent). Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
