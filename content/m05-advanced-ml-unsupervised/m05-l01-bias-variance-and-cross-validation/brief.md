---
lesson_id: M05-L01
title: Bias-variance and cross-validation
module: M05
brief_status: approved
outcomes: [OUT-M05-01]
objectives:
  - "You will be able to diagnose underfitting (high bias) and overfitting (high variance) from a model's training and validation scores."
  - "You will be able to run k-fold cross-validation with cross_val_score and a shuffled KFold, and report the mean and standard deviation of the scores."
  - "You will be able to choose model complexity, such as polynomial degree, with cross-validation on training data only and keep the test set for one final check."
prerequisites: [M04-L07]
recommended: []
duration_minutes: 80
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: "Kharif crop yield against seasonal rainfall (synthetic): yield rises with rain, then falls when fields flood, so a straight line underfits and a wiggly curve overfits."
  alternatives:
    - region: global
      description: "Farm yield from eight named field measurements, five of which matter (synthetic, 300 plots), to show that one train/test split gives a noisy score."
    - region: global
      description: "Studying for an exam by memorising past papers (overfitting) versus learning only the chapter titles (underfitting)."
datasets:
  - name: "Synthetic crop yield vs rainfall (80 plots, curved relationship plus noise)"
    source: "Generated in the notebook with numpy.random.default_rng(0): rain U(0,10), yield = 2 + 3.2*rain - 0.3*rain^2 + N(0,1.5)."
    license_status: synthetic-original
  - name: "Synthetic farm yield table (300 plots; rainfall_mm, fertiliser_kg, irrigation_hrs, soil_ph, soil_organic, temp_c, seed_quality, pest_index; yield_kg)"
    source: "Generated in the notebook with numpy.random.default_rng(0): standard-normal features; yield = 100 + 25*rainfall + 15*fertiliser + 10*irrigation + 8*soil_organic - 9*pest_index + normal noise (sd 40)."
    license_status: synthetic-original
resources_to_verify: [RES-SKLEARN-CROSS-VALIDATION, RES-SKLEARN-EX-UNDERFIT-OVERFIT, RES-SKLEARN-VALIDATION-CURVES]
misconceptions:
  - "Thinking a more complex model is always better because its training score is higher."
  - "Trusting one train/test split; the score moves with the random split, which is why cross-validation reports a mean and a spread."
  - "Using the test set inside cross-validation or to pick the degree, so the final test score is no longer an honest estimate."
  - "Scaling or creating features on all data before cross-validation (leakage); the preprocessing must sit inside the Pipeline that is cross-validated."
  - "Believing cross-validation produces the final model; it estimates performance, and the chosen setting is then refit on all training data."
exercise_plan:
  warm-up: "Given a table of (train, validation) scores for three models, label each 'underfit', 'good' or 'overfit' using the stated rule. Check: labels list equals the expected list exactly."
  practice: "Run cross_val_score(LinearRegression(), X, y, cv=KFold(5, shuffle=True, random_state=0), scoring='r2') on the synthetic farm yield table (X = the 8 features); store mean and std (numpy, ddof=0). Check: 5 scores, mean and std equal the reference within 1e-9 (reference run: mean 0.3351, std 0.0924; folds 0.185, 0.393, 0.400, 0.427, 0.270)."
  challenge: "On the crop data training portion (test_size=0.25, random_state=0), choose the polynomial degree 1-10 with the lowest 5-fold CV MSE (Pipeline of PolynomialFeatures, StandardScaler, LinearRegression; KFold shuffle random_state=0). Check: chosen degree equals the reference (2 in the reference run) and CV MSE of the chosen degree < CV MSE of degrees 1 and 10 (reference CV MSE: degree 1 5.806, degree 2 1.903, degree 10 2.659; training R-squared 0.032, 0.713, 0.738)."
quiz_focus:
  - "Train 0.99, validation 0.60: underfit or overfit? (single-choice) -- objective 1"
  - "Train 0.55, validation 0.54 on a hard problem: what to try next? (single-choice) -- objective 1"
  - "Predict the output of len(cross_val_score(model, X, y, cv=5)) (predict-output, executed) -- objective 2"
  - "Where should StandardScaler go when cross-validating? (single-choice; leakage) -- objective 3"
  - "True/false: you should pick the degree with the best test-set score -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, matplotlib, scikit-learn]
  colab_primer: false
  estimated_runtime_seconds: 25
accessibility:
  - "Under/good/overfit curve plots and the validation curve have text descriptions; CV scores are printed as a table."
  - "Training and validation lines differ by style (solid vs dashed) and labels."
  - "A k-fold diagram is drawn as a text grid of folds as well as an image."
  - "Reading works on a phone; running needs Colab or local Python (D-053)."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M05-L01 Bias-variance and cross-validation

## Summary
The learner learns the central trade-off of machine learning and the standard tool for measuring it reliably. Every later M05 lesson uses cross-validation to compare models and tune them.

## Learner profile and prerequisites
- Has finished M04 up to metrics (M04-L07): regression and classification metrics, splits, Pipelines, thresholds.
- Trees and KNN (M04-L05, M04-L06) are not required; examples use linear and polynomial models.

## Learning objectives
1. Diagnose under/overfitting. Evidence: warm-up; quiz q1, q2.
2. Run k-fold CV and report mean and spread. Evidence: practice; quiz q3.
3. Choose complexity with CV, test once. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** crop yield vs rainfall with a curved true relationship.
- **Alternatives (global):** synthetic farm yield table for CV spread; the exam-study analogy for intuition.

## Teaching sequence
1. **Hook (5 min):** two students and an exam (memorise vs understand).
2. **Intuition (15 min):** fit degree 1, 2 and 10 curves to crop data; bias = too simple, variance = too sensitive to the sample.
3. **Worked example (25 min):** scores vary with the split seed; k-fold diagram; cross_val_score; validation curve over degree.
4. **Formal detail (10 min):** bias-variance in words and a picture (no derivation); KFold vs StratifiedKFold; leakage-safe Pipelines.
5. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. The leakage case is shown as a "wrong vs right" pair of cells.

## Exercise plan
- **Warm-up:** label three models (objective 1).
- **Practice:** CV mean and std on the farm yield table (objective 2).
- **Challenge:** choose polynomial degree by CV (objective 3).
All CV splitters use shuffle=True, random_state=0.

## Quiz plan
Five questions: two for objective 1, one for objective 2, two for objective 3. q3 is predict-output and executed.

## Notebook plan
- numpy, matplotlib, scikit-learn; generated data only (seeded, no downloads).
- Cells: crop data, three fits, seed-sensitivity demo, CV, validation curve, exercises, quiz, summary.
- About 25 s on CPU (degree sweep calibration took under 1 s).

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-CROSS-VALIDATION -- User Guide 3.1 Cross-validation | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-EX-UNDERFIT-OVERFIT -- example "Underfitting vs. Overfitting" | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-VALIDATION-CURVES -- User Guide 3.5 Validation curves | public documentation | expected BSD-3-Clause (unverified) | link |
Data: both tables synthetic (original), generated in the notebook (D-057).

## Accessibility and low-bandwidth
See the front matter. Four small plots; no video.

## Risks and open questions
1. Learning curves (score vs training size) are shown once without an exercise. Confirm.
2. The bias-variance decomposition formula is not derived. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
