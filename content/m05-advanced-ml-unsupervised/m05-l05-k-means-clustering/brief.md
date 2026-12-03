---
lesson_id: M05-L05
title: K-means clustering
module: M05
brief_status: approved
outcomes:
- OUT-M05-04
objectives:
- 'You will be able to carry out one k-means iteration by hand: assign each point to its nearest centroid, then
  move each centroid to the mean of its points.'
- You will be able to cluster scaled customer data with scikit-learn's KMeans and describe each segment from its
  cluster centre in original units.
- You will be able to choose the number of clusters with the inertia elbow and the silhouette score, and name two
  situations where k-means gives misleading clusters.
prerequisites:
- M03-L04
- M00-L03
recommended: []
duration_minutes: 70
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: 'Customer segments for an online grocery service: monthly spend (rupees, thousands) and orders
      per month, to plan offers for each group (synthetic customers).'
  alternatives:
  - region: global
    description: Grouping iris flowers by measurements without using their species labels, then comparing the groups
      with the labels afterwards.
  - region: global
    description: Placing a few delivery depots so that each house is close to one depot (centroids as depots).
datasets:
- name: Synthetic customers (make_blobs, n_samples=400, centers=4, random_state=42), relabelled as spend and orders
  source: Generated in the notebook by sklearn.datasets.make_blobs, then shifted and scaled into plausible units.
  license_status: synthetic-original
- name: load_iris (bundled with scikit-learn), labels hidden during clustering
  source: sklearn.datasets.load_iris(); installed with scikit-learn, no download; origin described in its DESCR.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
- name: Six hand-written 2-D points for the manual iteration
  source: Written in the notebook.
  license_status: synthetic-original
resources_to_verify:
- RES-SKLEARN-CLUSTERING
- RES-SKLEARN-EX-KMEANS-SILHOUETTE
misconceptions:
- Thinking k-means finds the 'true' number of groups by itself; k is chosen by the user.
- Skipping scaling, so the feature in rupees dominates the feature in orders per month.
- Reading cluster numbers (0, 1, 2) as ranks or as matching the same segment across runs; they are arbitrary names.
- Expecting k-means to find long, curved or very unequal-sized groups; it prefers round, similar-sized clusters.
- Believing lower inertia always means a better k; inertia always falls as k grows.
exercise_plan:
  warm-up: 'For six given points and two starting centroids, compute assignments with numpy distances and the new
    centroids. Check: assignments equal the expected list and centroids match within 1e-12.'
  practice: 'Scale the synthetic customer data with StandardScaler and fit KMeans(n_clusters=4, n_init=10, random_state=0).
    Check: four distinct labels, inertia_ equals the reference within 1e-6 relative, and the centres transformed
    back to original units equal the reference within 1e-6.'
  challenge: 'Compute silhouette_score for k = 2..8 (n_init=10, random_state=0) and return the best k and the scores
    dict. Check: best_k == 4 (reference run: silhouette about 0.80 at k=4) and the scores equal the reference within
    1e-6.'
quiz_focus:
- Predict the new centroid of points (1,2), (3,4), (5,6) (predict-output, executed) -- objective 1
- What are the two repeated steps of k-means? (single-choice) -- objective 1
- 'Spend in rupees and orders per month: what to do before clustering? (single-choice) -- objective 2'
- 'Inertia keeps falling from k=2 to k=8: what does that tell you? (single-choice) -- objective 3'
- 'Two interleaving half-moons: will k-means separate them well? (true/false) -- objective 3'
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - pandas
  - matplotlib
  - scikit-learn
  colab_primer: false
  estimated_runtime_seconds: 20
accessibility:
- Cluster scatter plots use different marker shapes per cluster plus labels at the centres; each has a text description.
- Segment summaries are printed as a table in original units.
- The algorithm is first shown as a numbered list of plain-language steps.
- Reading works on a phone; running needs Colab or local Python (D-053).
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M05-L05 K-means clustering

## Summary
The learner meets unsupervised learning: finding groups in data with no labels. Its prerequisites are only scaling (M03-L04) and vectors (M00-L03), so it can be taken before or alongside the supervised lessons.

## Learner profile and prerequisites
- Knows vectors and distance (M00-L03), scaling (M03-L04) and the earlier M03 workflow.
- Must not assume any supervised-learning lesson (M04): no fit/predict on labels, no accuracy; silhouette is introduced from scratch.

## Learning objectives
1. One k-means iteration by hand. Evidence: warm-up; quiz q1, q2.
2. Scaled KMeans and segment description. Evidence: practice; quiz q3.
3. Choosing k and limits. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** online grocery customer segments (synthetic).
- **Alternatives (global):** iris without labels; delivery depots as centroids.

## Teaching sequence
1. **Hook (5 min):** a shop wants different offers for different kinds of customers but has no labels.
2. **Intuition (15 min):** depots and houses; assign, move, repeat, drawn on 6 points.
3. **Worked example (20 min):** scale, fit KMeans, describe segments in rupees and orders; n_init and random_state.
4. **Formal detail (10 min):** inertia; elbow plot; silhouette in words; failure cases (moons, unequal sizes).
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. The moons failure case is a short demo.

## Exercise plan
- **Warm-up:** manual iteration (objective 1).
- **Practice:** scaled KMeans and centres in original units (objective 2).
- **Challenge:** silhouette-based k (objective 3).
All random_state fixed.

## Quiz plan
Five questions: two for objective 1, one for objective 2, two for objective 3. q1 is predict-output and executed.

## Notebook plan
- numpy, pandas, matplotlib, scikit-learn.
- Cells: hand iteration, data, scaling, KMeans, segment table, elbow, silhouette, failure case, exercises, quiz, summary.
- About 20 s on CPU.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-CLUSTERING -- User Guide 2.3 Clustering | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-EX-KMEANS-SILHOUETTE -- example "Selecting the number of clusters with silhouette analysis on KMeans clustering" | public documentation | expected BSD-3-Clause (unverified) | link |
Data: synthetic (generated); iris bundled, data licence unverified.

## Accessibility and low-bandwidth
See the front matter.

## Risks and open questions
1. Customer data is synthetic and its segments are clean by design; the lesson says real segments are messier. Confirm.
2. Other clustering methods (DBSCAN, hierarchical) are named only. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
