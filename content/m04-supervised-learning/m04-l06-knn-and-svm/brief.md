---
lesson_id: M04-L06
title: KNN and SVM
module: M04
brief_status: approved
outcomes:
- OUT-M04-06
objectives:
- You will be able to predict a k-nearest-neighbours label by hand by computing distances to labelled points and
  taking the majority of the k closest.
- You will be able to show with a Pipeline that scaling features changes and usually improves distance-based models,
  and explain why.
- You will be able to fit support vector classifiers with linear and RBF kernels, explain the margin and the role
  of C, and compare their test accuracy on curved data.
prerequisites:
- M04-L04
- M03-L04
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: Recognising a wine's cultivar from chemical measurements whose scales differ by hundreds of times
      (bundled wine data).
  alternatives:
  - region: india
    description: Recommending a crop variety for a new farm by looking at the most similar existing farms (soil
      pH, rainfall, temperature), as a KNN story with synthetic numbers.
  - region: global
    description: Two interleaving half-moons of customer behaviour points that no straight line can separate (make_moons).
datasets:
- name: load_wine (bundled with scikit-learn, 178 rows x 13 features, 3 classes)
  source: sklearn.datasets.load_wine(); installed with scikit-learn, no download; DESCR states it is a copy of the
    UCI Wine recognition data.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
- name: make_moons (n_samples=300, noise=0.25, random_state=0)
  source: Generated in the notebook by sklearn.datasets.make_moons.
  license_status: synthetic-original
- name: Five hand-written 2-D points for the KNN warm-up
  source: Written in the notebook.
  license_status: synthetic-original
resources_to_verify:
- RES-SKLEARN-NEIGHBORS
- RES-SKLEARN-SVM
- RES-SKLEARN-EX-CLASSIFIER-COMPARISON
misconceptions:
- 'Skipping scaling for KNN or SVM; the feature with the biggest numbers dominates the distance (reference run on
  wine: KNN about 0.72 unscaled vs 0.96 scaled).'
- Thinking KNN 'learns' a formula during fit; it stores the training data and does the work at prediction time.
- Choosing k=1 because training accuracy is perfect; small k overfits, very large k underfits.
- Believing an SVM with a linear kernel can separate curved classes; the RBF kernel allows curved boundaries.
- Fitting the scaler on all data before splitting (leakage); scaling belongs inside the Pipeline.
exercise_plan:
  warm-up: 'Given five labelled 2-D points and a query point, compute Euclidean distances with numpy and return
    the 3-NN majority label. Check: distances match np.linalg.norm within 1e-12 and the label equals the reference.'
  practice: 'On load_wine (test_size=0.3, random_state=0, stratify=y) compare KNeighborsClassifier(5) without and
    with StandardScaler in a Pipeline. Check: both accuracies equal the reference within 1e-9 and scaled minus unscaled
    >= 0.1.'
  challenge: 'On make_moons(300, noise=0.25, random_state=0) with the same split settings, fit SVC(kernel=''linear'')
    and SVC(kernel=''rbf''); store accuracies and the better kernel name. Check: values equal the reference within
    1e-9 and better == ''rbf'' (reference run about 0.77 vs 0.93).'
quiz_focus:
- '3-NN vote: given distances and labels of 5 neighbours, predict the class (predict-output, executed) -- objective
  1'
- What does fit do for KNeighborsClassifier? (single-choice) -- objective 1
- 'Income in rupees and age in years: which dominates an unscaled distance? (single-choice) -- objective 2'
- What does a small C do to the SVM margin? (single-choice) -- objective 3
- 'True/false: a linear-kernel SVM can draw a curved boundary in the original features -- objective 3'
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - matplotlib
  - scikit-learn
  colab_primer: false
  estimated_runtime_seconds: 25
accessibility:
- Decision-boundary plots have text descriptions and accuracy tables; classes use different marker shapes.
- The margin diagram is described in words (two parallel lines, support vectors circled).
- Kernel ideas are explained with a picture and words before any formula; no kernel maths is required.
- Reading works on a phone; running needs Colab or local Python (D-053).
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M04-L06 KNN and SVM

## Summary
The learner meets two classic classifiers based on geometry: "look at your neighbours" (KNN) and "draw the widest street between classes" (SVM). Both make the M03-L04 scaling lesson concrete.

## Learner profile and prerequisites
- Knows classification with logistic regression (M04-L04) and scaling/feature engineering (M03-L04).
- Must not assume kernel maths or optimisation theory; the RBF kernel is described as "similarity that fades with distance".

## Learning objectives
1. KNN by hand. Evidence: warm-up; quiz q1, q2.
2. Scaling for distance models. Evidence: practice; quiz q3.
3. Linear vs RBF SVM, margin and C. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (global):** bundled wine data, whose feature scales differ widely.
- **Alternative (India):** crop-variety recommendation by similar farms (synthetic, intuition only).
- **Alternative (global):** make_moons for curved boundaries.

## Teaching sequence
1. **Hook (5 min):** "you are the average of your neighbours" for a new farm.
2. **Intuition (15 min):** KNN on paper; effect of k; distance distorted by units.
3. **Worked example (25 min):** wine with and without scaling; k sweep; SVM street picture; linear vs RBF on moons.
4. **Formal detail (10 min):** Euclidean distance formula; margin, support vectors, C and gamma in words.
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. Scaling and k=1 get notebook demos; leakage is avoided by using Pipelines throughout.

## Exercise plan
- **Warm-up:** KNN by hand (objective 1).
- **Practice:** scaled vs unscaled KNN (objective 2).
- **Challenge:** linear vs RBF SVC (objective 3).
Fixed random_state=0, stratified splits.

## Quiz plan
Five questions: two for objective 1, one for objective 2, two for objective 3. q1 is predict-output and executed.

## Notebook plan
- numpy, matplotlib, scikit-learn; bundled and generated data only.
- Cells: distances, KNN, scaling demo, k sweep, SVM boundaries, exercises, quiz, summary.
- About 25 s on CPU (boundary grids kept coarse).

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-SKLEARN-NEIGHBORS -- User Guide 1.6 Nearest Neighbors | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-SVM -- User Guide 1.4 Support Vector Machines | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-SKLEARN-EX-CLASSIFIER-COMPARISON -- example "Classifier comparison" | public documentation | expected BSD-3-Clause (unverified) | link |
Data: load_wine bundled, data licence unverified (RES-SKLEARN-TOY-DATASETS); make_moons generated.

## Accessibility and low-bandwidth
See the front matter. Boundary plots are small PNGs; no video.

## Risks and open questions
1. Two models in one lesson is dense; SVM theory stays visual. Confirm.
2. gamma is named but not tuned (tuning is M05-L04). Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
