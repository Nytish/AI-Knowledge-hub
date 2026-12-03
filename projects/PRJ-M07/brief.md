---
project_id: PRJ-M07
tier: portfolio
title: End-to-end project with demo (capstone)
prerequisites:
- M07-L01
- M07-L02
- M07-L03
- M07-L04
- M03-L07
estimated_hours: 15
datasets:
- name: Option A, scikit-learn bundled wine data (178 samples, 13 chemical measurements, 3 classes)
  source: scikit-learn.datasets.load_wine (bundled; no download); originally UCI Wine; CC BY 4.0 observed on the UCI dataset page (licence read on the dataset's own page; check it again before you rely on it)
  license_status: verified
- name: Option B, scikit-learn bundled breast cancer Wisconsin (diagnostic) data (569 samples, 30 measurements, 2 classes; teaching use only)
  source: scikit-learn.datasets.load_breast_cancer (bundled; no download); originally UCI; CC BY 4.0 observed on the UCI dataset page (licence read on the dataset's own page; check it again before you rely on it)
  license_status: verified
- name: Option C, made-up subscriber churn data (1500 rows, generated in the notebook with a fixed seed)
  source: original; every number invented
  license_status: synthetic-original
public_demo: optional
approval:
  approved_by: null
  approved_on: null
---

# Project: End-to-end project with demo (capstone)

## Goal
Take one small machine-learning project all the way from a written scope to a model you can run as a demo on your own computer, with the documentation another person needs to trust, reproduce and challenge it. This is the capstone: it asks you to use everything from the course, and the starter gives you only a skeleton. The skills on show are scoping, data sourcing and a data card (the "datasheet" of M07-L01), leakage-free model selection, error analysis, a model card and README with a chart, and a tested local demo.

## What you will hand in
- Your notebook (or a small repository) where every milestone check shows `Correct!`; the checks cover the basics only.
- A `README.md` (the six sections of M07-L03 plus a licence section) and a model card with your real numbers including the cross-validated spread, data source and licence, limits and intended use; the README contains one chart with alt text (M03-L07).
- A **project folder you keep** (`capstone_demo` when `KEEP_FILES = True`): the saved model, a pinned `requirements.txt`, the README, the model card and the chart; and a `predict` function that validates input, runnable on your own computer. (The temporary folder of `KEEP_FILES = False` is only so that automatic checks leave no files behind.)
- A 3-minute walkthrough you could present: the written notes are part of Milestone 5 (level 3 of *Documentation, reproducibility and demo* needs them); a recording is optional, and a recording is not needed to pass.
- A public demo is optional: you may keep everything private and self-assess with the rubric. The local demo is the main path; a free static page with your README and screenshots is an optional way to share it.

## Data
Choose **one** of three suggested projects (a switch at the top of the starter loads it), or propose your own with data that meet the same rules.

- **Option A, wine cultivar.** Predict which of three grape cultivars a wine comes from, using 13 chemical measurements. Bundled with scikit-learn; origin UCI; CC BY 4.0. Small and clean: a good first pass, but be careful about claiming too much from 178 rows. **It repeats the worked example of M07-L02** (same data, models, metric and cross-validation), so use it as a warm-up and choose B, C or your own data for a portfolio piece.
- **Option B, breast cancer (teaching data).** Predict malignant or benign from 30 measurements of cell nuclei. Bundled with scikit-learn; origin UCI; CC BY 4.0. A medical example for practice only: the model card must say clearly that it is not for any real medical decision, and you must discuss the cost of each kind of error.
- **Option C, subscriber churn.** Predict which subscribers of an imaginary streaming service cancel next month. Made-up data from a seeded generator, with one column that leaks the outcome; finding it is part of the job. Content licence CC BY-SA 4.0.
- **Your own project.** Allowed data: seeded synthetic data you generate, or the datasets bundled in scikit-learn whose licence this course has verified (iris, wine, breast_cancer, digits; CC BY 4.0). Do not use `load_diabetes` (no clear licence), do not download data at run time, and do not use personal data. Say in your data card where the data come from and under which licence; if you cannot name the licence, do not use it.

## Steps
This project walks through the four capstone lessons. Each milestone in the starter says which lesson it uses.

1. **Scope the project (M07-L01).** Write the question, user, decision, success metric and what is out of scope. Complete the data card (the datasheet of M07-L01: source, licence, size, known issues). Look at the data for leakage and missing values before modelling, and write down how that changed or narrowed your scope.
2. **Seal the test set and set a baseline (M07-L01, M07-L02).** Split with a seed, then compute a baseline with the same metric you will use for the real models.
3. **Select a model (M07-L02).** Compare at least three candidates from two model families with cross-validation inside Pipelines, using the training rows only; tune one setting with a small grid, fitted on the training rows only. Choose with the rule of M07-L02: a difference counts as real only if it is larger than the spread, and between tied models prefer the simpler one (or justify your choice with numbers). Write down why you chose what you chose and what you did not do.
4. **Test once and analyse the errors (M07-L02).** One test run. Confusion matrix, per-class recall, the list of misclassified rows, and your honest reading of what they have in common: write what you computed separately from what you guess, and say how uncertain a test set of this size is. For the medical option, discuss the cost of each kind of error with its count. Draw one chart of the model comparison (M03-L07).
5. **Write the model card and README (M07-L03).** Intended use, data, metrics, limitations (including the pickle warning), ethical considerations that are exactly true for your data; a README with Problem, Data and licence, Method, Results (with the spread and the chart with alt text), Limitations and How to run, plus Licence, that lets a stranger run and judge the project; write the notes of the story you would tell in three minutes.
6. **Package and run a local demo (M07-L04).** Save the model into your project folder, reload it, write a `predict` function that validates its input and warns when a value is outside the training range, test it with good and bad inputs, and pin the requirements in `requirements.txt` next to the model. Run the demo on your own computer (the reference solution also writes a small `demo.py` and runs it in a fresh process; you can do the same). If you later add a small web interface (for example Gradio), its function is the one you tested here; hosting it publicly is optional and no paid plan is needed.

## How it is assessed
See `rubric.yaml` (same folder): five criteria scored 0 to 3, 15 points in all, 10 or more passes. Self-assessment or optional peer review in GitHub Discussions. Open the starter in Colab: <https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/projects/PRJ-M07/starter.ipynb> (free; a Google account is needed for Colab only; `OWNER` is a placeholder until the repository exists). A complete reference solution for Option A (the other two options also run), `reference-solution.ipynb`, sits in the same folder; look at it after you have tried each milestone.

## Privacy
Do not publish personal data. Public portfolios are optional; a private README plus screenshots is a valid alternative. Do not put keys, tokens or private data in a notebook, a repository or a demo. If you do share a demo, anyone who can open it can read what you put in it.

## Stretch goals
- Bring in your own question and data (under the rules above) and rewrite the scope and data card for it.
- Add a calibration plot and a cost-based decision threshold, and explain what a wrong answer costs in your project.
- Build the small web interface and write a short guide for running it locally; keep the hosted copy optional.
- Ask a peer to reproduce your README from scratch in a fresh Colab session and fix what confuses them.
