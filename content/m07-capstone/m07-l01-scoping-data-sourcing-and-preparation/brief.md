---
lesson_id: M07-L01
title: Scoping, data sourcing and preparation
module: M07
brief_status: approved
outcomes:
- OUT-M07-01
objectives:
- You will be able to write a project scope (problem, users, target variable, success metric with a baseline, constraints,
  ethical risks) and check it against a scoping checklist.
- You will be able to choose a data source and record its origin, licence and known limitations in a short datasheet,
  preferring synthetic or library-bundled data.
- 'You will be able to prepare a dataset reproducibly: find missing values, duplicates and leakage columns, and
  split train and test sets with a fixed seed before any fitting.'
prerequisites:
- M05-L04
- M05-L06
recommended:
- CX-L01
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: A small online shop wants to predict which orders will arrive late so it can warn customers early
      (seeded synthetic order data).
  alternatives:
  - region: india
    description: Predicting a low/medium/high yield category for smallholder plots from rainfall, soil and sowing-date
      features (seeded synthetic data).
  - region: global
    description: Classifying wine cultivars from chemical measurements with scikit-learn's bundled wine dataset,
      for learners who prefer real measurements.
datasets:
- name: Late-delivery orders (about 1,000 rows, with planted missing values, duplicates and a leakage column)
  source: Generated in the notebook with numpy, fixed seed
  license_status: synthetic-original
- name: Wine recognition data via sklearn.datasets.load_wine
  source: Bundled with scikit-learn (no download); data licence not yet confirmed
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
resources_to_verify:
- RES-SKLEARN-TOY-DATASETS
- RES-HF-DATASET-CARDS
- RES-PANDAS-DOCS
misconceptions:
- Starting from a model ('I want to use a neural network') instead of a problem and a decision someone will make.
- Any data found online can be used; licence, consent and personal data must be checked first.
- Preprocessing (scaling, imputing) the whole dataset before splitting; this leaks test information.
- A column recorded after the outcome (e.g. 'refund_issued') is a great feature; it is leakage and will not exist
  at prediction time.
- Accuracy is the default metric even when only 10% of orders are late; a do-nothing baseline already scores 90%.
exercise_plan:
  warm-up: 'Fill a scope dict and write check_scope(scope) returning missing or vague fields (e.g. metric without
    a baseline value). Check: an incomplete example returns the expected list; the learner''s completed scope returns
    [].'
  practice: 'Write clean(df) that drops exact duplicates and returns a report of missing values per column. Check:
    row count and the report dict equal precomputed values for the synthetic data.'
  challenge: 'Identify and drop the leakage column, then write make_split(df, target, seed) with a stratified 80/20
    split. Check: leakage column absent, train/test sizes equal precomputed values (80/20 of the cleaned rows),
    no shared index, class ratio within 1 percentage point in both parts.'
quiz_focus:
- Which scope item is missing from 'Predict late orders with high accuracy'? (single-choice) -- objective 1
- Baseline accuracy when 10% of orders are late (predict-output, executed) -- objective 1
- What must a datasheet record about a dataset? (multiple-choice) -- objective 2
- 'True/false: fitting a scaler before the train/test split is fine -- objective 3'
- Spot the leakage column in a list of five column names (single-choice) -- objective 3
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - pandas
  - scikit-learn
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
- The scoping canvas is a text template (headings and bullet prompts), not an image.
- Data-quality findings are printed as text tables; any chart has a one-sentence text summary.
- 'No downloads: data is generated in the notebook or bundled with scikit-learn.'
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M07-L01 Scoping, data sourcing and preparation

## Summary
The capstone starts here: the learner turns a vague idea into a scoped, measurable project and a clean, documented, leak-free dataset. A seeded synthetic dataset with planted problems makes every check exact (D-050). The outputs (scope, datasheet, split) feed M07-L02 to M07-L04.

## Learner profile and prerequisites
- Requires M05-L04 (hyperparameter tuning and class imbalance) and M05-L06 (PCA), plus pandas and train/test splits.
- CX-L01 (Git) is recommended so the project can be versioned from day one.
- Must not assume: access to private or scraped data, a GPU or any paid service.

## Learning objectives
1. Scope with metric and baseline. Evidence: warm-up; quiz q1, q2.
2. Data source and datasheet. Evidence: worked example; quiz q3.
3. Reproducible, leak-free preparation. Evidence: practice, challenge; quiz q4, q5.

## Context examples
- **Primary (global):** late-delivery prediction for a small shop (synthetic).
- **Alternative (India):** crop-yield category for smallholder plots (synthetic).
- **Alternative (global):** bundled wine data for a real-measurement option.

## Teaching sequence
1. **Hook (5 min):** a project that scored 99% and was useless (leakage story, described generically).
2. **Scoping (15 min):** canvas: decision, user, target, metric, baseline, constraints, harms; checklist.
3. **Data sourcing (10 min):** synthetic, bundled, open-licensed; datasheet fields; dataset cards as an example format.
4. **Preparation (25 min):** missing values, duplicates, leakage, stratified split with a seed; preprocessing fitted on train only.
5. **Exercises and quiz (20 min).**

## Common misconceptions
See the front matter. The worked example plants all five problems in the synthetic data and fixes them one by one.

## Exercise plan
- **Warm-up:** scope checker. **Practice:** cleaning report. **Challenge:** remove leakage and make a stratified split.
Checks use exact values from the seeded data; they fail on the `...` starter and pass on the reference solution.

## Quiz plan
Two questions for objective 1, one for objective 2, two for objective 3. The baseline predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- numpy, pandas, scikit-learn; synthetic data with fixed seed; optional `load_wine` path.
- Cells: setup, scope template, data generation, datasheet, cleaning, leakage, split, three exercise pairs, quiz, summary. Runtime about 15 s.

## Resources and licences
- RES-SKLEARN-TOY-DATASETS (catalogue, unverified; data licence not confirmed) -- link; used only via `load_wine`, data not redistributed.
- RES-HF-DATASET-CARDS (proposed in resources/pending/WO-A4.yaml; expected Apache-2.0, unverified) -- link as a datasheet model.
- RES-PANDAS-DOCS (catalogue) -- link.

## Accessibility and low-bandwidth
See the front matter. Text-first; the capstone templates are plain Markdown the learner can copy.

## Risks and open questions
1. The wine dataset's licence is unverified; it is optional and could be dropped if verification fails.
2. Learners may want their own data; the lesson allows it only with a recorded licence and no personal data.
3. Resources unverified; verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
