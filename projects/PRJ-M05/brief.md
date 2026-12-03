---
project_id: PRJ-M05
tier: portfolio
title: Customer segmentation
prerequisites:
- M05-L01
- M05-L02
- M05-L03
- M05-L04
- M05-L05
- M05-L06
- M03-L07
estimated_hours: 8
datasets:
- name: Made-up shop customers (1200 rows, generated in the notebook with a fixed seed)
  source: original; every number invented
  license_status: synthetic-original
public_demo: optional
approval:
  approved_by: null
  approved_on: null
---

# Project: Customer segmentation

## Goal
Find useful groups among customers with k-means, and show that you can tell a useful grouping from a pretty accident. You prepare features (log-transform, scale), choose the number of groups with evidence, check that the groups are stable, describe them in original units, name them, attach an action to each, and say plainly what the groups are not. Clustering has no answer key, so this project is assessed on reasoning more than on any one number.

## What you will hand in
- Your notebook, with every milestone check showing `Correct!`.
- A short README or text cells: the question, features and why, how you chose k, the stability result, the profile table with your segment names, the actions, the caveats.
- A public demo is optional: you may keep everything private and self-assess with the rubric.

## Data
A seeded generator in the notebook makes 1200 made-up customers of an imaginary online shop: days since last order, orders and spend in the last 12 months, tenure, support tickets, share of discounted orders, and sales channel (app, web or store). The numbers are drawn from four hidden groups; the notebook keeps the hidden group of each customer aside and lets you compare with it once, only to calibrate how far to trust the methods (real data never come with that answer). Origin: original, generated in the notebook, no download, released with the project's text licence (CC BY-SA 4.0). Nobody in the data is real.

## Steps
1. **Prepare features.** Find skewed columns, apply a log transform, standardise; keep the original table unchanged.
2. **Choose k.** Fit k = 2 to 8; compare inertia and silhouette; decide and write your reasoning (the silhouette favours the smallest k here, so you must argue).
3. **Fit and profile.** Fit the final model; show cluster sizes and the mean of each feature in original units, plus the app share per cluster.
4. **Check stability.** Refit on random 80 % subsets and compare groupings with the adjusted Rand index; look once at the agreement with the hidden groups. Stability tells you whether the grouping is repeatable, the agreement tells you whether it is right; they can differ.
5. **Name, act, caveat.** Name each segment from the numbers, give one concrete action each, and write the caveats, including which kinds of personal or sensitive attribute you would leave out and why (the made-up table has only behaviour columns, so this is about what you would not add).

## How it is assessed
See `rubric.yaml` (same folder): five criteria scored 0 to 3, 15 points in all, 9 or more passes. Self-assessment or optional peer review in GitHub Discussions. Open the starter in Colab: <https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/projects/PRJ-M05/starter.ipynb> (free; Colab needs a Google account, the local Jupyter path needs none; `OWNER` is a placeholder until the repository exists). A complete reference solution, `reference-solution.ipynb`, sits in the same folder; look at it after you have tried each milestone.

## Privacy
Do not publish personal data. Public portfolios are optional; a private README plus screenshots is a valid alternative. Customer segmentation on real people raises privacy and fairness questions (consent, profiling, unequal treatment); this project uses made-up data on purpose. Do not replace it with downloaded customer records.

## Stretch goals
- Run a second method (hierarchical clustering or a Gaussian mixture) and compare the groupings.
- Plot the groups in two dimensions with PCA and say what the plot hides.
- Show how the groups change if you do not log-transform, and explain why.
- Design a simple test (control group) that would show whether your suggested action works.
