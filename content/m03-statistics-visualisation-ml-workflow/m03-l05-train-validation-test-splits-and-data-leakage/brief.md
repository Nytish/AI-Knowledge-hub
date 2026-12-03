---
lesson_id: M03-L05
title: Train/validation/test splits and data leakage
module: M03
brief_status: approved
outcomes: [OUT-M03-05, OUT-M03-06]
objectives:
  - "You will be able to split a dataset reproducibly into training, validation and test sets with train_test_split (random_state, stratify) and explain the job of each set."
  - "You will be able to fit preprocessing (such as a scaler) on the training set only and apply it to the validation and test sets, and explain why fitting on all the data leaks information."
  - "You will be able to identify common sources of data leakage (a column that is only known after the outcome, duplicate rows across splits, using future data, preprocessing before splitting) and remove them from a workflow."
prerequisites: [M03-L04]
recommended: []
duration_minutes: 85
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "Predicting which subscribers of a mobile-data plan will cancel next month (churn) from usage, plan price, support calls and tenure; one column, 'cancellation_fee_paid', is only known after a customer has left."
  alternatives:
    - region: india
      description: "Prepaid mobile recharges: predicting whether a customer will recharge again within 30 days, where monthly records must be split by time, not at random, to avoid using the future."
    - region: global
      description: "An exam where students saw the exact questions while practising: a high score no longer measures learning; the test set must stay unseen."
datasets:
  - name: "Synthetic subscriber churn data (1 000 rows)"
    source: "Generated in the notebook with np.random.default_rng(77): usage, price, support calls and tenure drawn from simple distributions; churn from a logistic function of them plus noise; a leaky column derived from churn; 40 duplicated rows injected for the duplicates demo; invented values"
    license_status: synthetic-original
  - name: "Synthetic monthly recharge records (12 months x 200 customers)"
    source: "Generated in the notebook with np.random.default_rng(78); used for the time-based split demonstration only; invented values"
    license_status: synthetic-original
resources_to_verify: [RES-SKLEARN-TRAIN-TEST-SPLIT, RES-SKLEARN-PITFALLS]
misconceptions:
  - "Using the test set to choose settings and then reporting its score as the final result; once used for choices, it is no longer an unbiased check (that is the validation set's job)."
  - "Scaling or imputing the whole dataset before splitting; the training step then 'knows' statistics of the test data."
  - "Believing a very high score is good news; a suspiciously high score is often a sign of leakage."
  - "Splitting time-ordered data at random, so the model trains on the future and is tested on the past."
  - "Expecting a different random_state to give the same split; random_state fixes the shuffle so results are reproducible, it does not make the split better."
exercise_plan:
  warm-up: "Split the churn data into 60/20/20 train, validation and test sets with two calls to train_test_split (random_state=0, stratify on churn). Check: sizes are (600, 200, 200), the three index sets are disjoint, and each set's churn rate is within 0.02 of the overall rate. (Objective 1)"
  practice: "Fit a StandardScaler on X_train only and transform X_train, X_val and X_test. Check: np.allclose(scaler.mean_, X_train.mean(axis=0)), scaler.mean_ differs from the full-data mean (the leaky version), and the transformed shapes match the inputs. (Objective 2)"
  challenge: "Given a churn table with three suspicious features and duplicated rows, set leaky_columns to the columns that would not be known at prediction time, remove duplicates before splitting, and report val_score_leaky and val_score_clean for the given LogisticRegression model. Check: set(leaky_columns) equals the reference, no row of the cleaned validation set appears in the cleaned training set, and val_score_leaky > val_score_clean (asserted, with the gap printed). (Objective 3)"
quiz_focus:
  - "Which set do you use to choose between two scaling methods? (single-choice; validation, not test) -- objective 1"
  - "Predict the sizes printed after splitting 50 rows with test_size=0.2 (predict-output, executed by the validator) -- objective 1"
  - "A scaler is fitted on all 1 000 rows before splitting. What is wrong? (spot-the-problem) -- objective 2"
  - "Which feature leaks when predicting churn next month: tenure, support calls this month, or 'account closed date'? (single-choice) -- objective 3"
  - "Monthly sales from 2021 to 2024: which split avoids using the future? (single-choice; time-based split) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas, matplotlib, scikit-learn]
  colab_primer: false
  estimated_runtime_seconds: 30
accessibility:
  - "The train/validation/test diagram (one bar divided into three parts, then a timeline for time-based splits) has a full text description, and the sizes are printed as numbers."
  - "Parts of the diagram are labelled with words and patterns as well as colour; any plot uses a colour-blind-safe palette."
  - "Model scores are printed as text with a sentence explaining them; no result is shown only in a chart."
  - "Readable on a phone; running the notebook is easier on a laptop."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M03-L05 Train/validation/test splits and data leakage

## Summary
After this lesson a learner can split data so that model scores are honest, fit preprocessing on training data only, and spot leaks that make a model look better than it is. It follows scaling (M03-L04) because "fit on train, transform the rest" completes the fit/transform idea, and it prepares pipelines (M03-L06), which prevent preprocessing leakage by design.

## Learner profile and prerequisites
- Arrives knowing scaling, one-hot encoding and fit/transform (M03-L04), and pandas cleaning and selection (M02).
- Has not trained a model yet. The lesson uses scikit-learn's `LogisticRegression` as a given black box with `fit`, `predict` and `score` (accuracy); how it works is taught in M04.
- Must not assume: evaluation metrics beyond accuracy, or cross-validation (M03-L06).

## Learning objectives
1. Split reproducibly into train/validation/test and explain each role. Evidence: warm-up; quiz q1, q2.
2. Fit preprocessing on train only and apply to the rest. Evidence: practice; quiz q3.
3. Identify and remove leakage sources. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (global):** mobile-data subscriber churn with a leaky "cancellation fee paid" column.
- **Alternative (India):** prepaid recharge records split by month to avoid using the future; synthetic.
- **Alternative (global):** students who saw the exam questions in advance (analogy for test-set leakage).

## Teaching sequence
1. **Hook (5 min):** a model scores near-perfect accuracy on churn; then the leaky column is removed and the score drops. Exact scores come from running the seeded notebook.
2. **Three sets (15 min):** analogy (practice, mock exam, final exam); `train_test_split` twice; `stratify` and `random_state`.
3. **Preprocessing leakage (15 min):** fit scaler on all data versus on train only; compare `scaler.mean_`.
4. **Other leaks (15 min):** target leakage (known only after the outcome), duplicates across splits, time order; a four-question leakage checklist.
5. **Practice and quiz (35 min).**

## Common misconceptions
See the front matter. Each has a "Common mistakes" entry; the "suspiciously high score" pattern is shown with real output from the notebook.

## Exercise plan
- **Warm-up (obj. 1):** 60/20/20 stratified split; check sizes, disjointness and class rates.
- **Practice (obj. 2):** train-only scaler; check fitted means, difference from the leaky means, and shapes.
- **Challenge (obj. 3):** find leaky columns, remove duplicates, compare validation scores; check the column set, no overlap and the score ordering.
Score checks assert an ordering, not an exact value, unless the reference value is reproducible with the fixed seed.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q1, q2), objective 2 (q3), objective 3 (q4, q5). q2 is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- `numpy`, `pandas`, `matplotlib`, `scikit-learn` (all preinstalled in Colab); no downloads.
- First code cell builds both datasets (generators in `datasets`); `LogisticRegression(max_iter=1000)` keeps fitting fast and warning-free.
- Cells: setup, three sets, preprocessing leakage, other leaks with checklist, three exercise pairs, quiz, summary. Runtime under 30 s.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-SKLEARN-TRAIN-TEST-SPLIT -- scikit-learn API: train_test_split (proposed) | public documentation | BSD-3-Clause expected | link |
| RES-SKLEARN-PITFALLS -- scikit-learn: Common pitfalls and recommended practices (proposed) | public documentation | BSD-3-Clause expected | link |

Datasets are synthetic and generated in the notebook. Both resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. One small SVG diagram; no other images are needed.

## Risks and open questions
1. Using `LogisticRegression` before M04 is a forward reference; the lesson treats it as a black box. Alternative: `DummyClassifier` plus a simple threshold rule. Confirm.
2. With synthetic data the size of the leakage effect depends on the generator; the generator is tuned so that the gap is clearly visible, and the lesson says the data is invented.
3. Two outcomes in one lesson (splits and leakage) make it the densest in M03; duration 85 minutes. Confirm.

## Owner approval
Pending.
