---
lesson_id: M05B-L03
title: Embeddings
module: M05B
brief_status: approved
outcomes:
- OUT-M05B-03
objectives:
- You will be able to explain an embedding as a vector in which similar items lie close together and compute cosine
  similarity between vectors with numpy.
- You will be able to use nn.Embedding to look up vectors for integer IDs and show that the lookup equals a one-hot
  vector multiplied by the embedding table.
- You will be able to extract hidden-layer vectors from a trained digit network, find nearest neighbours by cosine
  similarity, and measure how often the nearest neighbour has the same label.
prerequisites:
- M05B-L02
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: A grocery catalogue where items such as rice, wheat, mango and banana get small hand-made vectors,
      so similar items (grains, fruits) sit close together.
  alternatives:
  - region: global
    description: 'Handwritten digits: the 32 numbers a trained network computes for each image act as an embedding,
      and look-alike digits are neighbours.'
  - region: global
    description: Music or film recommendations ('people who liked this also liked'), as a story for learned item
      vectors.
datasets:
- name: Hand-made toy item vectors (8 items x 3 dimensions)
  source: Written in the notebook; values chosen by the author for teaching.
  license_status: synthetic-original
- name: load_digits (bundled with scikit-learn, 1797 images of 8x8 pixels)
  source: sklearn.datasets.load_digits(); installed with scikit-learn, no download; DESCR states it is a copy of
    the test set of the UCI handwritten digits data.
  resource_id: RES-SKLEARN-TOY-DATASETS
  license_status: verified
resources_to_verify:
- RES-PYTORCH-WORD-EMBEDDINGS
- RES-PYTORCH-NN-EMBEDDING
- RES-HF-LLM-COURSE-SEMANTIC-SEARCH
misconceptions:
- Thinking each embedding dimension has a fixed human meaning; learned dimensions are usually not individually interpretable.
- Using raw distance when vector lengths differ a lot; cosine similarity compares direction.
- Believing nn.Embedding is a special pre-trained dictionary; it starts random and only becomes meaningful through
  training.
- Assuming embeddings from one model can be compared with another model's; each model has its own space.
- Feeding category IDs as plain numbers (1, 2, 3) to a linear model, which implies order and distance that do not
  exist.
exercise_plan:
  warm-up: 'Write cosine(a, b) with numpy and compare ''rice'' with ''wheat'' and with ''mango'' in the toy table.
    Check: cosine of a vector with itself == 1 within 1e-12, values equal the reference within 1e-9, and rice-wheat
    > rice-mango.'
  practice: 'After torch.manual_seed(0) create nn.Embedding(5, 3); look up ID 2 and compute one_hot(2) @ weight.
    Check: torch.allclose of the two results and output shape (1, 3).'
  challenge: 'Train the M05B-L02 network (same seeds and split), take the 32-value ReLU hidden layer for test images,
    and compute the share of test images whose most cosine-similar other test image has the same label. Check: share
    >= 0.90 (reference run about 0.97).'
quiz_focus:
- Predict the output of cosine([1, 0], [0, 1]) (predict-output, executed) -- objective 1
- 'Two vectors point the same way but one is twice as long: cosine similarity? (single-choice) -- objective 1'
- What does nn.Embedding(1000, 16) store? (single-choice) -- objective 2
- Why not feed product IDs 1, 2, 3 as plain numbers? (single-choice) -- objective 2
- 'The nearest neighbour of a ''3'' is an ''8'': what might that say about the embedding? (single-choice) -- objective
  3'
notebook:
  cpu_only: true
  extra_packages:
  - numpy
  - matplotlib
  - scikit-learn
  - torch
  colab_primer: false
  estimated_runtime_seconds: 40
accessibility:
- The 2-D map of item vectors and the PCA plot of digit embeddings use text labels on points (not colour alone)
  and have text descriptions.
- Similarity tables are printed as text with item names.
- Cosine similarity is explained as 'how much two arrows point the same way' before the formula.
- Reading works on a phone; running needs Colab or local Python (D-053).
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M05B-L03 Embeddings

## Summary
The learner understands embeddings, the vectors that let networks represent words, products and images by meaning. It is the direct bridge to attention (M05B-L04) and to retrieval in the generative-AI module.

## Learner profile and prerequisites
- Can train a small PyTorch network on digits (M05B-L02); knows vectors and dot products (M00-L03, via the chain).
- PCA (M05-L06) is not a prerequisite; when the lesson plots embeddings in 2-D it uses PCA as a black box with one sentence of explanation.

## Learning objectives
1. Embeddings and cosine similarity. Evidence: warm-up; quiz q1, q2.
2. nn.Embedding as a lookup table. Evidence: practice; quiz q3, q4.
3. Hidden-layer embeddings and neighbours. Evidence: challenge; quiz q5.

## Context examples
- **Primary (India):** grocery item vectors (rice, wheat, dal, mango, banana...).
- **Alternatives (global):** digit embeddings from the trained network; recommendation story.

## Teaching sequence
1. **Hook (5 min):** a shop search for "rice" should also suggest "basmati", not "batteries".
2. **Intuition (15 min):** items as arrows; closeness as meaning; one-hot vs dense vectors.
3. **Worked example (25 min):** toy table and cosine; nn.Embedding lookup and one-hot equivalence; hidden-layer vectors of digits, nearest neighbours, 2-D plot.
4. **Formal detail (10 min):** cosine formula; embeddings are trained with the rest of the network; word embeddings and sentence embeddings named (no model download).
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. The "IDs as numbers" mistake is shown with a tiny linear-model demo.

## Exercise plan
- **Warm-up:** cosine on toy vectors (objective 1).
- **Practice:** nn.Embedding vs one-hot (objective 2).
- **Challenge:** nearest-neighbour label agreement (objective 3). A top-5 check was rejected during calibration because neighbours of a single query were mixed; the share-of-test-set check is stable.
Seeds fixed as in M05B-L02.

## Quiz plan
Five questions: two each for objectives 1 and 2, one for objective 3. q1 is predict-output and executed.

## Notebook plan
- numpy, matplotlib, scikit-learn, torch (CPU). No pre-trained models or downloads (D-051); any optional cell that would load a sentence-embedding model is guarded by RUN_OPTIONAL = False.
- Cells: toy table, cosine, nn.Embedding, digit network, hidden vectors, neighbours, 2-D plot, exercises, quiz, summary.
- About 40 s on CPU.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-PYTORCH-WORD-EMBEDDINGS -- tutorial "Word Embeddings: Encoding Lexical Semantics" | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-PYTORCH-NN-EMBEDDING -- torch.nn.Embedding API reference | public documentation | expected BSD-3-Clause style (unverified) | link |
| RES-HF-LLM-COURSE-SEMANTIC-SEARCH -- LLM Course chapter 5, "Semantic search with FAISS" | free to access | expected Apache-2.0 (unverified) | link |
Data: toy vectors original; load_digits bundled, data licence unverified.

## Accessibility and low-bandwidth
See the front matter.

## Risks and open questions
1. The Hugging Face page uses downloaded models; it is a further-reading link only. Confirm.
2. The toy item vectors are hand-made and say so; they are not learned. Confirm.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
