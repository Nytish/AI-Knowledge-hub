---
lesson_id: M04-L02
title: Multiple regression, MSE and R-squared
module: M04
brief_status: approved
outcomes: [OUT-M04-01, OUT-M04-02]
objectives:
  - "You will be able to fit a regression with several features and interpret each coefficient as the change in prediction when that feature rises by one unit and the others stay fixed."
  - "You will be able to compute MSE, RMSE and R-squared by hand with numpy and match scikit-learn's mean_squared_error and r2_score."
  - "You will be able to compare two regression models on the same test split and explain why test R-squared, not training R-squared, decides, and what an R-squared near 0 or below 0 means."
prerequisites: [M04-L01]
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: "Flat prices from area, number of bedrooms and distance to the nearest metro station (synthetic), extending the M04-L01 example."
  alternatives:
    - region: global
      description: "Crop yield predicted from ten named field measurements, only some of which matter (synthetic, 442 plots, noisy)."
    - region: india
      description: "Crop yield from monsoon rainfall and fertiliser (synthetic), used in the quiz."
datasets:
  - name: "Synthetic flat prices (area_sqft, bedrooms, metro_km, price_lakh)"
    source: "Generated in the notebook with numpy.random.default_rng(0); known generating coefficients so learners can compare fitted to true values."
    license_status: synthetic-original
  - name: "Synthetic crop yield table (442 plots; rainfall_mm, fertiliser_kg, irrigation_hrs, soil_ph, soil_organic, temp_c, seed_quality, sowing_delay, pest_index, field_slope; yield_kg)"
    source: "Generated in the notebook with numpy.random.default_rng(42): standard-normal features; yield = 150 + 40*rainfall + 25*fertiliser + 15*irrigation + 10*soil_organic - 12*pest_index - 8*sowing_delay + normal noise (sd 30); the other four features are pure noise."
    license_status: synthetic-original
resources_to_verify: [RES-SKLEARN-LINEAR-MODELS, RES-SKLEARN-MODEL-EVALUATION]
misconceptions:
  - "Reading a coefficient as the total effect of a feature, forgetting 'holding the other features fixed'."
  - "Comparing coefficient sizes across features with different units to decide which feature 'matters most'."
  - "Believing R-squared cannot be negative; on test data a model worse than predicting the mean gives R-squared below 0."
  - "Judging a model by training R-squared; adding features never lowers training R-squared, even useless ones."
  - "Treating MSE as being in the target's units; it is in squared units, RMSE is back in lakh."
exercise_plan:
  warm-up: "For five given y and y_pred values, compute mse, rmse and r2 with numpy only. Check: each equals the sklearn value within 1e-9."
  practice: "Fit LinearRegression on the synthetic flat data (test_size=0.25, random_state=0). Generator: rng=default_rng(0), 200 flats, area_sqft U(400,1800), bedrooms integer 1-4, metro_km U(0.2,10), price_lakh = 10 + 0.06*area + 4*bedrooms - 2.5*metro_km + N(0,8). Check: each coefficient within 15% of its generating value (reference run: coefficients 0.0608, 3.67, -2.66; largest relative gap 8.2%) and test R-squared equals the reference 0.9548 within 1e-6 (test MSE 43.62, train R-squared 0.9213)."
  challenge: "On the synthetic crop table (test_size=0.2, random_state=42) fit a rainfall_mm-only model and an all-features model; store both test R-squared values and name the better model. Check: values equal the reference within 1e-6 and better == 'all' (reference run: 0.3667 vs 0.6029)."
quiz_focus:
  - "Interpret the metro_km coefficient -2.5 holding area and bedrooms fixed (single-choice) -- objective 1"
  - "Predict the output of mean_squared_error([2,4],[3,4]) (predict-output, executed) -- objective 2"
  - "Units of MSE vs RMSE for prices in lakh (single-choice) -- objective 2"
  - "True/false: R-squared on test data can be negative -- objective 3"
  - "A useless random feature raises training R-squared; which number reveals it? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas, matplotlib, scikit-learn]
  colab_primer: false
  estimated_runtime_seconds: 20
accessibility:
  - "The predicted-vs-actual plot has a text description; the metrics are printed in a small table with units."
  - "No information is carried by colour alone; the diagonal reference line is dashed and labelled."
  - "Formulas for MSE and R-squared are first given in words ('average squared miss', 'share of variation explained')."
  - "Reading works on a phone; running needs Colab or local Python (D-053)."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M04-L02 Multiple regression, MSE and R-squared

## Summary
The learner moves from one feature to several and learns to score regression models with MSE, RMSE and R-squared. These metrics are needed before gradient descent (M04-L03), which minimises MSE.

## Learner profile and prerequisites
- Has fitted a one-feature LinearRegression and read residuals (M04-L01); knows splits and pipelines (M03-L05, M03-L06) and scaling (M03-L04).
- Must not assume matrix algebra beyond M00-L03 or any knowledge of optimisation; the fitting method stays "least squares, done for us".

## Learning objectives
1. Interpret multi-feature coefficients. Evidence: practice; quiz q1.
2. Compute MSE, RMSE, R-squared by hand. Evidence: warm-up; quiz q2, q3.
3. Compare models on test data. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** synthetic flats with area, bedrooms and metro distance; generating coefficients are known, so fitted vs true can be compared.
- **Alternative (global):** a synthetic crop-yield table with ten named features, some of them noise, for an honest noisy comparison.
- **Alternative (India):** crop yield in the quiz.

## Teaching sequence
1. **Hook (5 min):** two flats with the same area but different metro distance sell at different prices; one feature is not enough.
2. **Intuition (12 min):** "holding others fixed" with a two-flat comparison; a metric is one number summarising many residuals.
3. **Worked example (25 min):** fit, read coefficients next to true values, compute MSE/RMSE/R-squared by hand then with sklearn.
4. **Formal detail (13 min):** formulas; R-squared = 1 - SSE/SST; negative R-squared demo with a bad model; useless-feature demo on train vs test.
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. Each gets a short demo in the notebook (random noise feature, a constant-prediction model, a units table).

## Exercise plan
- **Warm-up:** hand-computed metrics vs sklearn (objective 2).
- **Practice:** multi-feature fit with tolerance on coefficients (objective 1).
- **Challenge:** two-model comparison on fixed split (objective 3).
Fixed seeds and random_state throughout; float checks use stated tolerances.

## Quiz plan
Five questions: one for objective 1, two for objective 2, two for objective 3. q2 is predict-output and executed. Probes units, negative R-squared and training-score optimism.

## Notebook plan
- Packages: numpy, pandas, matplotlib, scikit-learn; all data generated in the notebook with fixed seeds, no downloads.
- Cells: data generator, fit and coefficient table, metric functions, demos, three exercise pairs, quiz, summary.
- About 20 s on CPU.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-LINEAR-MODELS -- User Guide 1.1 Linear Models | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-MODEL-EVALUATION -- User Guide 3.4 Metrics and scoring | public documentation | expected BSD-3-Clause (unverified) | link |
Data: both tables synthetic (original), generated in the notebook; no external dataset (D-057).

## Accessibility and low-bandwidth
See the front matter. Two small plots; no video.

## Risks and open questions
1. The crop table's features are standardised (mean 0, sd 1), so its coefficients are per standard deviation; the lesson says so and uses it only for model comparison. Confirm.
2. Adjusted R-squared is mentioned in one line, not taught. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
