---
lesson_id: M06-L03
title: "Embeddings and vector databases"
module: M06
brief_status: approved
outcomes: [OUT-M06-05]
objectives:
  - "You will be able to represent short texts as vectors, with scikit-learn's TfidfVectorizer and with tiny hand-made embeddings, and explain what closeness between two vectors means."
  - "You will be able to compute cosine similarity with numpy and rank documents for a query, matching the result of sklearn.metrics.pairwise.cosine_similarity."
  - "You will be able to build a mini vector index (add, normalise, top-k search) and explain how approximate nearest-neighbour search in a vector database trades accuracy for speed."
prerequisites: [M06-L01, M05B-L03]
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "Searching the 12-question FAQ of a fictional community library so that 'When can I return books?' finds the opening-hours answer."
  alternatives:
    - region: india
      description: "Matching a farmer's question about irrigation timing to the closest of a few original advisory notes."
    - region: global
      description: "Finding similar recipes from short ingredient lists, where 'chickpea' and 'garbanzo' show what word counting cannot see."
datasets:
  - name: "Library FAQ and advisory notes (about 20 original short texts) plus hand-made 4-dimensional embeddings"
    source: "Written for this lesson inside the notebook"
    license_status: synthetic-original
resources_to_verify: [RES-SKLEARN-TFIDF, RES-SKLEARN-NEIGHBORS, RES-NUMPY-DOCS]
misconceptions:
  - "TF-IDF understands meaning; it matches words, so synonyms ('car' vs 'automobile') score zero, which learned embeddings address."
  - "Cosine similarity and Euclidean distance always give different rankings; after normalising vectors to length 1 they rank the same."
  - "Vectors from two different embedding models can be compared with each other."
  - "A vector database is required to do semantic search; for a few thousand items a numpy matrix is enough."
  - "The most similar document must contain the correct answer; similarity is not correctness."
exercise_plan:
  warm-up: "Write cosine(a, b) with numpy. Check: equals sklearn's cosine_similarity to 1e-9 on three pairs; zero-vector input raises ValueError."
  practice: "Write top_k(query_vec, matrix, k) returning document indices in descending similarity. Check: matches a brute-force reference on the FAQ TF-IDF matrix for three queries."
  challenge: "Implement class MiniIndex with add(ids, vectors) and search(vector, k) that normalises vectors and returns (id, score) pairs. Check: same results as brute force, correct ids after two add calls, empty-index search returns []."
quiz_focus:
  - "Why does TF-IDF give 'car' and 'automobile' zero similarity? (single-choice) -- objective 1"
  - "Predict cosine([1,0],[1,1]) rounded to 3 decimals (predict-output, executed) -- objective 2"
  - "True/false: after normalising, ranking by cosine and by Euclidean distance agrees -- objective 2"
  - "What does an approximate nearest-neighbour index give up? (single-choice) -- objective 3"
  - "Can you compare embeddings from two different models? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, scikit-learn]
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
  - "The 2-D 'texts as arrows' diagram has a text description and is repeated as a printed table of coordinates and angles."
  - "Similarity rankings are printed as text tables; no information depends on colour."
  - "No model download: embeddings are TF-IDF or hand-made, so the notebook runs offline in seconds."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: M06-L03 Embeddings and vector databases

## Summary
The learner turns text into vectors and searches by similarity, which is the core of semantic search and of RAG (M06-L04). TF-IDF and tiny hand-made embeddings keep everything on CPU with no downloads (D-051). A 30-line mini index shows what vector databases do and why they use approximate search at scale.

## Learner profile and prerequisites
- Requires M06-L01 and M05B-L03 (Embeddings), plus numpy arrays and dot products.
- Must not assume: linear algebra beyond dot product and vector length; any account or download.

## Learning objectives
1. Texts as vectors (TF-IDF, hand-made embeddings). Evidence: worked example; quiz q1.
2. Cosine similarity and ranking. Evidence: warm-up, practice; quiz q2, q3.
3. Mini vector index and approximate search. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (global):** a library FAQ search.
- **Alternative (India):** farmer questions matched to advisory notes (original text).
- **Alternative (global):** recipe similarity, to show the synonym limit of word counting.

## Teaching sequence
1. **Hook (5 min):** keyword search fails on "When can I return books?"; can we search by meaning?
2. **Intuition (15 min):** texts as arrows; angle = similarity; hand-made 4-D embeddings where 'return' and 'due date' point the same way.
3. **Worked example (20 min):** TfidfVectorizer on the FAQ, cosine in numpy, ranking, comparison with sklearn.
4. **Vector databases (10 min):** mini index; exact vs approximate search (HNSW, IVF as ideas); tools such as FAISS, Chroma or pgvector named only as examples ("examples at the time of writing (2026); check current options").
5. **Exercises and quiz (25 min).**

## Common misconceptions
See the front matter. The synonym failure and the normalisation equivalence are both shown with runnable cells.

## Exercise plan
- **Warm-up:** cosine function. **Practice:** top-k ranking. **Challenge:** MiniIndex class.
Each check compares with a brute-force or sklearn reference; all checks fail on the `...` starter and pass on the reference solution.

## Quiz plan
One question for objective 1, two for objective 2, two for objective 3. The cosine predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- numpy and scikit-learn only; all texts written in the notebook (synthetic-original).
- Cells: setup, texts, hand-made embeddings, TF-IDF, cosine and ranking, mini index, three exercise pairs, quiz, summary.
- An optional cell computing neural sentence embeddings (model download) is guarded by `RUN_OPTIONAL = False`. Runtime about 15 s.

## Resources and licences
- RES-SKLEARN-TFIDF and RES-SKLEARN-NEIGHBORS (proposed in resources/pending/WO-A4.yaml; scikit-learn docs, expected BSD-3-Clause, unverified) -- link.
- RES-NUMPY-DOCS (catalogue) -- link for dot product and norms.
Data: original short texts, synthetic-original.

## Accessibility and low-bandwidth
See the front matter. One small SVG; no video; no model weights downloaded.

## Risks and open questions
1. TF-IDF is not a learned embedding; the lesson says so explicitly and shows learned embeddings only in the optional cell. Confirm this trade-off for D-051.
2. Vector-database products change fast; only concepts are assessed.
3. Resources unverified; verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
