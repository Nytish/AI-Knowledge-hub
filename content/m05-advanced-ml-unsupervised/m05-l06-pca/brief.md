---
lesson_id: M05-L06
title: PCA
module: M05
brief_status: approved
outcomes:
- OUT-M05-06
objectives:
- You will be able to explain principal components as new axes along the directions of greatest spread and read
  explained_variance_ratio_ for a fitted PCA.
- You will be able to apply StandardScaler and PCA to a dataset and choose the number of components that keeps a
  target share (for example 90%) of the variance.
- You will be able to project data to two components for a plot, reconstruct it with inverse_transform, and explain
  what information is lost and why scaling changes the result.
prerequisites:
- M00-L03
- M03-L04
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: 'Handwritten digits: 64 pixel values per image compressed to a few numbers and plotted in 2-D (bundled
      digits data).'
  alternatives:
  - region: india
    description: Summarising many soil and weather measurements per district into two 'overall conditions' scores
      for a map (synthetic, intuition only).
  - region: global
    description: Wine chemistry with features on very different scales (bundled wine data), to show why scaling
      before PCA matters.
datasets:
- name: load_digits (bundled with scikit-learn, 1797 images of 8x8 pixels)
  source: sklearn.datasets.load_digits(); installed with scikit-learn, no download; DESCR states it is a copy of
    the test set of the UCI handwritten digits data.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
- name: load_wine (bundled with scikit-learn)
  source: sklearn.datasets.load_wine(); copy of the UCI Wine recognition data per DESCR.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
- name: Synthetic correlated 2-D points (200 rows)
  source: Generated in the notebook with numpy.random.default_rng(0).
  license_status: synthetic-original
resources_to_verify:
- RES-SKLEARN-DECOMPOSITION
- RES-SKLEARN-EX-PCA-IRIS
misconceptions:
- Thinking PCA selects a subset of the original features; each component is a weighted mix of all features.
- 'Skipping scaling: on unscaled wine data one large-valued feature gives the first component about 99.8% of the
  variance in the reference run, versus about 36% after scaling.'
- Believing PCA uses the labels or finds the best directions for classification; it is unsupervised and only follows
  spread.
- Treating a 2-D PCA plot as showing everything; most of the variance may lie in components not shown.
- Fitting PCA on all data before a train/test split (leakage), instead of inside a Pipeline.
exercise_plan:
  warm-up: 'Fit PCA(2) on the synthetic correlated 2-D points. Check: explained_variance_ratio_ sums to 1 within
    1e-9, the first ratio > 0.9, and the components are unit length within 1e-9.'
  practice: 'On load_digits (no scaling, as pixels share one scale), find the smallest number of components whose
    cumulative explained variance reaches 0.90. Check: n_components == 21 (reference run; 29 for 0.95).'
  challenge: 'On load_wine, compute the first explained variance ratio without and with StandardScaler, and the
    mean squared reconstruction error of scaled data with 2 components. Check: values equal the reference within
    1e-6 and unscaled_first > 0.99 > scaled_first.'
quiz_focus:
- What is the first principal component? (single-choice) -- objective 1
- Predict the output of round(PCA().fit(X).explained_variance_ratio_.sum(), 6) for a small given X (predict-output,
  executed) -- objective 1
- 'Cumulative variance [0.4, 0.7, 0.85, 0.93]: how many components for 90%? (single-choice) -- objective 2'
- Why does unscaled wine data give one dominant component? (single-choice) -- objective 3
- 'True/false: PCA uses class labels to find its components -- objective 3'
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - matplotlib
  - scikit-learn
  colab_primer: false
  estimated_runtime_seconds: 20
accessibility:
- The 2-D digits scatter uses digit characters as markers (not colour alone) and has a text description; the cumulative-variance
  plot also prints a table.
- Reconstructed digit images are shown with a text note of their reconstruction error.
- Variance and projection are explained with a picture and words before any matrix notation.
- Reading works on a phone; running needs Colab or local Python (D-053).
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M05-L06 PCA

## Summary
The learner compresses many features into a few informative ones for plotting, speed and noise reduction. Like k-means, it needs only vectors (M00-L03) and scaling (M03-L04), and it prepares the idea of "learned representations" used in M05B-L03 (embeddings).

## Learner profile and prerequisites
- Knows vectors, dot products and matrices (M00-L03) and scaling (M03-L04).
- Must not assume eigenvectors, SVD or any M04 lesson; components are taught geometrically.

## Learning objectives
1. Components and explained variance. Evidence: warm-up; quiz q1, q2.
2. Choosing a number of components. Evidence: practice; quiz q3.
3. Projection, reconstruction, scaling. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (global):** handwritten digits from 64 pixels to 2-D.
- **Alternatives:** district soil-and-weather summary (India, intuition only) and wine scaling demo (global).

## Teaching sequence
1. **Hook (5 min):** you cannot plot 64 dimensions; can 2 numbers keep most of the picture?
2. **Intuition (15 min):** a cloud of 2-D points, rotate the axes to the longest direction; shadow (projection) analogy.
3. **Worked example (25 min):** PCA on synthetic 2-D data; digits 2-D plot; cumulative variance; reconstruction images.
4. **Formal detail (10 min):** components as unit vectors, projection as a dot product, variance share; scaling and Pipelines.
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. The wine scaling demo and a "PCA ignores labels" demo are included.

## Exercise plan
- **Warm-up:** 2-D PCA checks (objective 1).
- **Practice:** components for 90% variance on digits (objective 2).
- **Challenge:** wine scaling and reconstruction (objective 3).
Fixed seed for the synthetic data; PCA solver left at default and results checked with tolerances.

## Quiz plan
Five questions: two for objective 1, one for objective 2, two for objective 3. q2 is predict-output and executed.

## Notebook plan
- numpy, matplotlib, scikit-learn; bundled and generated data only.
- Cells: 2-D intuition, digits projection, cumulative variance, reconstruction, wine scaling, exercises, quiz, summary.
- About 20 s on CPU.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-DECOMPOSITION -- User Guide 2.5 Decomposing signals in components | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-EX-PCA-IRIS -- example "Principal Component Analysis (PCA) on Iris Dataset" | public documentation | expected BSD-3-Clause (unverified) | link |
Data: digits and wine bundled, data licence unverified (RES-SKLEARN-TOY-DATASETS); synthetic points original.

## Accessibility and low-bandwidth
See the front matter. Digit images are tiny (8x8) and cheap to show.

## Risks and open questions
1. t-SNE/UMAP are named as non-linear alternatives only. Confirm.
2. The sign of a component can flip between library versions; checks avoid depending on sign. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
