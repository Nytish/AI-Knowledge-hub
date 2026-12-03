---
project_id: PRJ-M02
tier: guided
title: Clean a messy public-style dataset
prerequisites:
- M02-L01
- M02-L02
- M02-L03
- M02-L04
- M02-L05
- M02-L06
estimated_hours: 5
datasets:
- name: Synthetic 'public-style' crop statistics (generated in the notebook, seed
    2026)
  source: original; every number invented
  license_status: synthetic-original
public_demo: optional
approval:
  approved_by: null
  approved_on: null
---

# Project: Clean a messy public-style dataset

## Goal
Take a deliberately messy table of the kind that government and research portals publish and turn it into a clean, documented, reusable dataset: tidy column names, one spelling per state and crop, numbers stored as text converted properly, missing-value markers recognised, duplicates removed after cleaning, impossible values flagged (not silently deleted), and a data dictionary plus a licence note. You practise pandas (module M02) and the habit of recording every decision.

## What you will hand in
- The completed notebook (every check shows `Correct!`).
- A short `README.md` (a cleaning log): data source, the problems you found, what you did about each, what you chose *not* to do and why, and your licence checklist.
- Optional: the cleaned CSV and the data dictionary. A public demo is optional: you may keep everything private and self-assess with the rubric.

## Data
To keep the project free, offline and licence-safe, the notebook generates a **synthetic** crop-statistics table (6 states, 3 districts, 3 crops, 6 crop years) with a fixed seed. It imitates problems that are common in published tables (inconsistent spellings, numbers stored as text, missing-value markers, duplicates) but **every number is invented** and says nothing about real agriculture. Origin: original, generated in the notebook, no download, released with the project's text licence (CC BY-SA 4.0).

**Using a real portal later.** Portals such as data.gov.in or Our World in Data are places where you could practise this once you finish the project. Before you use any real dataset, check its licence from the dataset's own page; you do not need to download it to do this. Portals differ in where they show it: look near the title, in the metadata table and in the footer for a licence, terms-of-use or citation line, copy its exact name and the attribution it asks for, note the page address and the date, and remember that "free to download" is not "free to reuse and share". Milestone 6 gives you a checklist. We have not verified the licence of any specific dataset, so always read the live page; if there is no clear licence, ask the publisher or choose another dataset. Never share personal data, even if a table was published.

## New tools in this project
Module M02 did not teach these, so the starter notebook introduces each in a box ("New tools in this project") with a tiny example and a link to the official documentation: the pandas `.str` accessor, one small regular expression (or an equivalent character loop), `quantile` with `groupby(...).transform(your_function)`, and `nunique`, `map` and `to_csv`. Tukey fences are explained again in M03-L01.

## Steps
1. **Audit** the raw table: shape, exact duplicates, spelling variants, numbers stored as text.
2. **Tidy the column names** with a reusable function (original table unchanged).
3. **One spelling per state and crop**: match by letters only, then find the spellings that still do not match (an old state name) and add an alias.
4. **Numbers and years**: remove thousands separators, turn every missing marker into a real missing value, extract the first year of `2018-19`.
5. **Assemble `clean_dataset(raw)`**: clean, then drop duplicates on the key columns, compute yield, flag outliers per crop with Tukey fences, sort.
6. **Document and save**: count removed rows, write a data dictionary, save a CSV, and fill in the licence checklist.

Open `starter.ipynb` in Google Colab, Jupyter or a local Python 3 setup with pandas. A `reference-solution.ipynb` exists: try each milestone yourself first. Expect about 4 to 6 hours.

## How it is assessed
See `rubric.yaml` (same folder, shown below on the website). Self-assessment, or optional peer review in GitHub Discussions.

## Privacy
Do not publish personal data. A public portfolio is optional: a private README plus screenshots, or a zip shared only with a mentor, is a valid way to hand in and to self-assess with the rubric. The synthetic table contains no personal data; if you later apply your function to a real table, check for personal columns first.

## Stretch goals
- Add automatic checks (for example `assert` statements) that run on every new table before it is accepted.
- Compare per-crop fences with a robust alternative (median and MAD) and explain the difference.
- Write the cleaning as a reusable `.py` module with a command-line entry point.
- Choose a real small dataset whose licence you have verified, apply the same steps and document them the same way.
