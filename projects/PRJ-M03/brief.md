---
project_id: PRJ-M03
tier: guided
title: Exploratory analysis report
prerequisites:
- M03-L01
- M03-L02
- M03-L03
- M03-L04
- M03-L05
- M03-L06
- M03-L07
estimated_hours: 5
datasets:
- name: Wine recognition dataset (178 wines, 13 measurements, 3 cultivars)
  source: sklearn.datasets.load_wine (copy of the UCI Machine Learning Repository
    dataset); CC BY 4.0 observed on the UCI page
  license_status: verified
public_demo: optional
approval:
  approved_by: null
  approved_on: null
---

# Project: Exploratory analysis report

## Goal
Explore a small real dataset the way an analyst does and report it honestly: describe the data, draw clear charts, find relationships, prepare the data without leaking test information, check with a baseline that the patterns carry signal, and finish with three evidence-backed findings, one limitation, and a chart whose title states the finding. You combine statistics, plotting and the ML workflow (module M03).

## What you will hand in
- The completed notebook (every check shows `Correct!`).
- A one-page report (a README or a Markdown cell): the question, the data with its licence and attribution, three findings each pointing to its chart, alt text for every chart (chart type, variables, key finding with numbers; M03-L07), one limitation, how conclusions might change with other data, and next steps.
- A public demo is optional: you may keep everything private and self-assess with the rubric.

## Data
The wine recognition dataset: 178 wines described by 13 chemical measurements and 3 grape cultivars. It is loaded from the installed scikit-learn library (`sklearn.datasets.load_wine`), so nothing is downloaded. Origin: a copy of the dataset on the UCI Machine Learning Repository, which states the licence CC BY 4.0; credit the UCI Machine Learning Repository and the dataset's creators in your report, taking the citation from the UCI page rather than from the scikit-learn description. The description gives no measurement units, so do not invent any. Chemistry measurements only: this is not medical or food-safety advice and the dataset cannot tell you about the quality of real wines today.

## New tools in this project
Module M03 did not teach these, so the starter notebook introduces each in a box ("New tools in this project") with a tiny example and a link to the official documentation: `sns.heatmap` (with a diverging colour map and `center=0`), hiding the diagonal of a correlation matrix (`where`, `stack`), `DummyClassifier` as a baseline, `value_counts().to_dict()`, and how to write alt text for a chart.

## Steps
1. **Describe the data**: size, class counts, missing values, and three different views of "most variable".
2. **One honest chart**: overlaid semi-transparent histograms of one feature by cultivar, with title, labels (units only if the dataset states them) and legend.
3. **Relationships**: correlation matrix, the strongest positive and negative pairs, and a heatmap of the signed correlations with a diverging scale centred on 0.
4. **Split first, then scale**: stratified train/test split and a scaler fitted on the training data only.
5. **Is there signal?** A scaler + logistic regression pipeline against a "most frequent class" baseline, scored on the test set.
6. **Tell the story**: three numeric findings, one limitation, alt text for each chart and a final chart whose title states the finding.

Open `starter.ipynb` in Google Colab or a local Python 3 setup with pandas, matplotlib, seaborn and scikit-learn. A `reference-solution.ipynb` exists: try each milestone yourself first. Expect about 4 to 6 hours.

## How it is assessed
See `rubric.yaml` (same folder, shown below on the website). Self-assessment, or optional peer review in GitHub Discussions.

## Privacy
Do not publish personal data. A public portfolio is optional: a private README plus screenshots, or a zip shared only with a mentor, is a valid way to hand in and to self-assess with the rubric. The wine data contains no personal data. If you replace it with your own data, remove names and identifiers first.

## Stretch goals
- Repeat the analysis on `load_iris` or `load_digits` (CC BY 4.0 on the UCI pages per the catalogue) and compare what changes.
- Use cross-validation instead of one split and report the spread of the scores.
- Add a second chart type (pair plot or box plots) and decide, with reasons, which one belongs in the report.
- Write a 150-word summary for a reader with no statistics background and ask someone to explain it back to you.
