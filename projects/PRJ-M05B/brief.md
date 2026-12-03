---
project_id: PRJ-M05B
tier: portfolio
title: Digit classifier
prerequisites:
- M05B-L01
- M05B-L02
- M05B-L03
- M05B-L04
- M03-L07
estimated_hours: 8
datasets:
- name: scikit-learn bundled digits (1797 images, 8 x 8 pixels; originally from the UCI optical recognition of handwritten digits data)
  source: scikit-learn.datasets.load_digits (bundled in the library; no download)
  license_status: CC BY 4.0 (observed on the UCI dataset page)
public_demo: optional
approval:
  approved_by: null
  approved_on: null
---

# Project: Digit classifier

## Goal
Train and judge an image classifier the honest way: three-way split, simple baselines first, a small neural network in PyTorch, an error analysis that looks at the actual wrong images, two robustness tests, and one final test run with an uncertainty interval. You learn when a neural network is worth it (here the plain logistic regression is a strong rival) and why a high accuracy on tidy images does not mean it can read anyone's handwriting.

## What you will hand in
- Your notebook, with every milestone check showing `Correct!`.
- A short README or text cells: data and licence, the split, baselines, network design, training curve, confusion-matrix reading, robustness numbers, final result with interval, limits.
- A public demo is optional: you may keep everything private and self-assess with the rubric.

## Data
The 8 x 8 greyscale `digits` images that ship inside scikit-learn (`load_digits`): 1797 images, ten classes, pixel values 0 to 16. The notebook needs no download. Origin: the UCI Machine Learning Repository optical-recognition data; licence CC BY 4.0 as observed on the dataset page, so credit the source in your README. This course uses only bundled datasets whose licence could be checked (iris, wine, breast_cancer, digits); `load_diabetes` is not used because no licence could be observed for it, and you should not download other image sets for this project. The ten digits are about equally common (174 to 183 images each), which you should state in your write-up.

## Steps
1. **Flatten, scale, split.** 1797 x 64 values between 0 and 1; stratified train (60 %), validation (20 %) and test (20 %) sets.
2. **Baselines.** Majority class and a logistic regression on the pixels, scored on validation.
3. **A small network.** One hidden layer, cross-entropy loss, Adam, 60 epochs on the CPU; record validation accuracy per epoch and draw the training curve (what does it say about over- or under-fitting?).
4. **Choose a model, then see where it goes wrong.** Choose between the logistic regression and the network on validation accuracy; with that chosen model: confusion matrix, most confused pair, hardest digit, look at nine wrong images and write what you see.
5. **How fragile is it?** Accuracy of the chosen model under added noise, and when every image is moved one pixel to the right.
6. **Test once, report.** Score the chosen model, and only that one, once on the test set, give an approximate 95 % interval, and write the limits.

## How it is assessed
See `rubric.yaml` (same folder): five criteria scored 0 to 3, 15 points in all, 9 or more passes. Self-assessment or optional peer review in GitHub Discussions. Open the starter in Colab: <https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/projects/PRJ-M05B/starter.ipynb> (free; Colab needs a Google account, the local Jupyter path needs none; `OWNER` is a placeholder until the repository exists). A complete reference solution, `reference-solution.ipynb`, sits in the same folder; look at it after you have tried each milestone.

## Privacy
Do not publish personal data. Public portfolios are optional; a private README plus screenshots is a valid alternative. If you extend the project with your own handwriting, use only your own samples, and do not publish handwriting of other people.

## Stretch goals
- Train the same network with a small amount of data augmentation (for example random one-pixel shifts) and see how the shift test changes.
- Try a small convolutional network and compare it with the one-hidden-layer network on the same split.
- Add a "reject" option: refuse to answer when the largest class probability is low, and measure the accuracy on the answered images.
- Draw your own digits on an 8 x 8 grid, run them through the model, and write down what happens.
