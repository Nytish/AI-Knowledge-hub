---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M06-L03"
title: "Embeddings and vector databases"
module: "M06"
objectives:
  - "You will be able to represent short texts as vectors, with scikit-learn's TfidfVectorizer and with tiny hand-made embeddings, and explain what closeness between two vectors means."
  - "You will be able to compute cosine similarity with numpy and rank documents for a query, matching the result of sklearn.metrics.pairwise.cosine_similarity."
  - "You will be able to build a mini vector index (add, normalise, top-k search) and explain how approximate nearest-neighbour search in a vector database trades accuracy for speed."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M06-L01", "M05B-L03"]
outcomes: ["OUT-M06-05"]
context_example: {region: global, description: "Searching the 12-question FAQ of a fictional community library so that 'When can I return books?' finds the opening-hours answer."}
resources: ["RES-SKLEARN-TFIDF", "RES-SKLEARN-NEIGHBORS", "RES-NUMPY-DOCS"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Embeddings and vector databases

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m06-generative-ai/m06-l03-embeddings-and-vector-databases/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M06-L01 (foundation models) and M05B-L03 (embeddings), plus numpy arrays and the dot product.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only. This lesson needs numpy and scikit-learn, so use option 3.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python, numpy and scikit-learn). It runs on any CPU in a few seconds and downloads nothing.

## Learning goals
By the end of this lesson:
1. You will be able to represent short texts as vectors, with scikit-learn's TfidfVectorizer and with tiny hand-made embeddings, and explain what closeness between two vectors means.
2. You will be able to compute cosine similarity with numpy and rank documents for a query, matching the result of sklearn.metrics.pairwise.cosine_similarity.
3. You will be able to build a mini vector index (add, normalise, top-k search) and explain how approximate nearest-neighbour search in a vector database trades accuracy for speed.

## Why it matters
A small community library (fictional) has a web page with 12 frequently asked questions. A reader types: *"When can I return books?"* The answer they need is the opening-hours entry, which says the library is open Monday to Saturday and that a drop box at the main door can be used outside these hours. But that entry does not contain the words "return" or "books". A keyword search shows the wrong entry or nothing.

Searching by **meaning** instead of by exact words is called *semantic search*. It powers "related articles", duplicate-question detection, recommendation, and above all **retrieval-augmented generation** (RAG, lesson M06-L04), where a language model is given the most relevant passages before it answers. The same idea helps match a farmer's question about irrigation timing to the closest advisory note, or find recipes that use "garbanzo" when you searched for "chickpea". All of it rests on two ideas from this lesson: turn texts into vectors, and find the nearest vectors fast.

## Intuition first
Picture every text as an **arrow** that starts at the same point. The direction of the arrow says what the text is about. Texts about similar things point in similar directions; unrelated texts point in very different directions.

An **embedding** is such an arrow written as a list of numbers (a *vector*). With 2 numbers we can draw it. In this lesson the first number says how much a text is about *time* and the second how much it is about *borrowing and returning*.

![A 2-D plot with four arrows from the origin: the query "When can I return books?" at 36.9 degrees, the opening-hours answer at 24.0 degrees (closest), the loan-period answer at 59.5 degrees and the borrow-limit answer at 84.3 degrees (furthest).](text-arrows.svg)

**Text description of the diagram.** The horizontal axis is "about time", the vertical axis "about borrowing / returning". Four arrows start at the origin. The query "When can I return books?" (thick, dashed) points to (0.8, 0.6), at 36.9 degrees. The opening-hours answer points to (0.9, 0.4), at 24.0 degrees: only 12.9 degrees from the query, the closest. The loan-period answer points to (0.5, 0.85), at 59.5 degrees. The borrow-limit answer points to (0.1, 1.0), at 84.3 degrees, the furthest from the query. The same numbers are printed as a table in Step 2.

**Closeness** between two texts means a **small angle** between their arrows. The usual measure is **cosine similarity**: 1 when the arrows point the same way, 0 when they are at right angles (nothing in common), -1 when they point in opposite directions. It ignores the arrows' lengths, so a long text and a short text about the same thing still count as similar.

Real embedding models use hundreds of numbers per text, learned from large amounts of text. We cannot draw that, but the maths is the same in 4 or 400 dimensions. In this lesson we use two kinds of vectors that need no download: **tiny hand-made embeddings** (numbers we chose ourselves to show the idea) and **TF-IDF** vectors (computed from word counts, Step 4). TF-IDF is *not* a learned embedding, and you will see exactly where it fails.

Finally, a **vector database** is a store of vectors with their ids that answers one question quickly: "which stored vectors are closest to this one?"

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what the code really printed.

The notebook's first code cell imports what these steps use: numpy (`np`) and, from scikit-learn, `TfidfVectorizer`, `cosine_similarity`, `NearestNeighbors` and `KMeans`. The FAQ texts shown in Step 1 are defined in the notebook too.

### Step 1 -- a keyword search that fails
The notebook stores the 12 FAQ entries as `(id, text)` pairs:

```python
faq = [
    ("hours", "Opening hours: we are open Monday to Saturday, 9:00 to 18:00. Outside these hours use the drop box at the main door."),
    ("borrow-limit", "How many books can I borrow? Members can borrow up to eight books at a time."),
    ("loan-period", "How long is a loan? A loan lasts three weeks. The due date is printed on your receipt."),
    ("renew", "Can I renew a loan? Yes, renew online or at the desk, up to two times."),
    ("late-fees", "What happens if I am late? A fee of 10 cents per day is charged for each late item."),
    ("join", "How do I join? Bring an identity document to the desk and we will make your free library card."),
    ("lost-card", "I lost my library card. Tell the desk; a replacement card costs one euro."),
    ("wifi", "Is there wifi? Yes. Ask the desk for the password; it changes every month."),
    ("printing", "Can I print? Printing costs 5 cents per page; pay at the desk."),
    ("children", "Are there activities for children? Story time is every Wednesday afternoon."),
    ("rooms", "Can I book a study room? Rooms can be reserved online for up to two hours."),
    ("donations", "Do you accept donated books? Yes, bring them to the desk in good condition."),
]
doc_ids = [d for d, _ in faq]
doc_texts = [t for _, t in faq]
query = "When can I return books?"

def words(text):
    return set(text.lower().replace("?", " ").replace(".", " ").replace(",", " ").split())

print("FAQ entries sharing a word with the query:")
for d, t in faq:
    shared = words(query) & words(t)
    if shared:
        print(f"  {d:13} shares {sorted(shared)}")
```

```text
FAQ entries sharing a word with the query:
  borrow-limit  shares ['books', 'can', 'i']
  renew         shares ['can', 'i']
  late-fees     shares ['i']
  join          shares ['i']
  lost-card     shares ['i']
  printing      shares ['can', 'i']
  rooms         shares ['can', 'i']
  donations     shares ['books']
```

The useful entry, `hours`, shares no word with the question at all.

### Step 2 -- hand-made embeddings
We give every entry 4 numbers: how much it is about *time*, *borrowing*, *money* and *digital services*. **We chose these numbers by hand** to show the idea; a learned model would compute (many more) numbers itself.

```python
dims = ["time", "borrowing", "money", "digital"]
hand = {
    "hours":        [0.9, 0.4, 0.0, 0.0],
    "borrow-limit": [0.1, 1.0, 0.0, 0.0],
    "loan-period":  [0.5, 0.85, 0.0, 0.0],
    "renew":        [0.3, 0.8, 0.0, 0.5],
    "late-fees":    [0.4, 0.3, 0.85, 0.0],
    "join":         [0.1, 0.4, 0.0, 0.2],
    "lost-card":    [0.0, 0.2, 0.6, 0.1],
    "wifi":         [0.0, 0.0, 0.0, 1.0],
    "printing":     [0.0, 0.0, 0.7, 0.6],
    "children":     [0.6, 0.1, 0.0, 0.0],
    "rooms":        [0.6, 0.0, 0.0, 0.6],
    "donations":    [0.0, 0.7, 0.0, 0.0],
}
H = np.array([hand[d] for d in doc_ids])
q_hand = np.array([0.8, 0.6, 0.0, 0.0])      # hand-made embedding of "When can I return books?"
print("matrix shape:", H.shape)

# Only the first two numbers (time, borrowing), as 2-D arrows, with their angle from the x-axis:
print("text         | time | borrowing | angle")
for name, v in [("query", q_hand), ("hours", H[0]), ("loan-period", H[2]), ("borrow-limit", H[1])]:
    angle = np.degrees(np.arctan2(v[1], v[0]))
    print(f"{name:12} | {v[0]:4.2f} | {v[1]:9.2f} | {angle:4.1f} deg")
```

```text
matrix shape: (12, 4)
text         | time | borrowing | angle
query        | 0.80 |      0.60 | 36.9 deg
hours        | 0.90 |      0.40 | 24.0 deg
loan-period  | 0.50 |      0.85 | 59.5 deg
borrow-limit | 0.10 |      1.00 | 84.3 deg
```

`H` is a matrix with one row per FAQ entry. `np.arctan2(y, x)` gives the angle of the arrow `(x, y)`; this is the table version of the diagram.

### Step 3 -- cosine similarity and ranking
`cos(a, b) = (a . b) / (|a| |b|)`: the dot product divided by the product of the lengths (`np.linalg.norm`).

```python
def cosine_demo(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

scores = np.array([cosine_demo(q_hand, row) for row in H])
order = np.argsort(-scores, kind="stable")      # indices, highest score first
print("rank | doc          | cosine")
for rank, i in enumerate(order[:4], start=1):
    print(f"{rank:4} | {doc_ids[i]:12} | {scores[i]:.3f}")
print("matches sklearn:", np.allclose(scores, cosine_similarity([q_hand], H)[0]))
```

```text
rank | doc          | cosine
   1 | hours        | 0.975
   2 | loan-period  | 0.923
   3 | children     | 0.888
   4 | renew        | 0.727
matches sklearn: True
```

`np.argsort(-scores)` returns the positions that sort the scores from highest to lowest; `kind="stable"` keeps equal scores in their original order. Our numpy result equals scikit-learn's `cosine_similarity`. Notice rank 3: "children" (story time) is about *time* too, so it scores high. **Similar is not the same as correct**: the top result still has to be checked.

### Step 4 -- TF-IDF vectors, and where they fail
**TF-IDF** (term frequency times inverse document frequency) gives each text one number per vocabulary word: high when the word is frequent in this text but rare in the others. `stop_words="english"` removes very common words such as "can", "I" and "when".

```python
vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(doc_texts)          # one row per FAQ entry
print("TF-IDF matrix:", X.shape, "(texts x vocabulary words)")

for q in ["When can I return books?", "My book is overdue, what do I pay?"]:
    s = cosine_similarity(vectorizer.transform([q]), X)[0]
    top = np.argsort(-s, kind="stable")[:3]
    print(q, "->", [(doc_ids[i], round(float(s[i]), 3)) for i in top])
```

```text
TF-IDF matrix: (12, 73) (texts x vocabulary words)
When can I return books? -> [('borrow-limit', 0.583), ('donations', 0.34), ('hours', 0.0)]
My book is overdue, what do I pay? -> [('printing', 0.294), ('rooms', 0.278), ('hours', 0.0)]
```

`fit_transform` learns the vocabulary from the FAQ and builds the matrix; `transform` turns a new query into a vector with the same vocabulary. TF-IDF matches **words, not meaning**: "return books" lands on `borrow-limit` (shared word "books") and "overdue ... pay" lands on `printing` (shared word "pay"). Synonyms score zero:

```python
recipes = ["chickpea salad with lemon", "garbanzo salad with lemon", "chickpea curry", "garbanzo curry"]
R = TfidfVectorizer().fit_transform(recipes)
print(np.round(cosine_similarity(R), 2))
```

```text
[[1.   0.75 0.35 0.  ]
 [0.75 1.   0.   0.35]
 [0.35 0.   1.   0.5 ]
 [0.   0.35 0.5  1.  ]]
```

Row 3, column 4: "chickpea curry" and "garbanzo curry", the same dish, get only 0.5, all of it from the word "curry". Learned embedding models, trained on lots of text, place synonyms close together. The notebook has an optional, switched-off cell (`RUN_OPTIONAL = False`) that shows how to compute such embeddings; it would download a model.

### Step 5 -- normalise once, then search with one matrix product
Dividing a vector by its length gives a vector of length 1 (**normalising**). For length-1 vectors, cosine similarity is just the dot product, so `Hn @ qn` scores all documents at once. And because `|a - b|^2 = 2 - 2 cos(a, b)` for length-1 vectors, Euclidean distance gives the **same ranking**.

```python
def normalise(M):
    M = np.asarray(M, dtype=float)
    return M / np.linalg.norm(M, axis=-1, keepdims=True)

Hn, qn = normalise(H), normalise(q_hand)
dots = Hn @ qn
dists = np.linalg.norm(Hn - qn, axis=1)
print("ranking by cosine:   ", [doc_ids[i] for i in np.argsort(-dots, kind="stable")[:4]])
print("ranking by distance: ", [doc_ids[i] for i in np.argsort(dists, kind="stable")[:4]])
print("|a-b|^2 == 2 - 2cos:", np.allclose(dists**2, 2 - 2 * dots))

nn = NearestNeighbors(n_neighbors=4, metric="cosine", algorithm="brute").fit(H)
_, idx = nn.kneighbors([q_hand])
print("sklearn NearestNeighbors:", [doc_ids[i] for i in idx[0]])
```

```text
ranking by cosine:    ['hours', 'loan-period', 'children', 'renew']
ranking by distance:  ['hours', 'loan-period', 'children', 'renew']
|a-b|^2 == 2 - 2cos: True
sklearn NearestNeighbors: ['hours', 'loan-period', 'children', 'renew']
```

`axis=-1, keepdims=True` divides each row by its own length. scikit-learn's `NearestNeighbors` with `algorithm="brute"` does the same exact search.

### Step 6 -- vectors from different models do not mix
Every embedding model has its own coordinate system. "Model B" below uses the same four ideas in a different order:

```python
to_model_b = [2, 3, 0, 1]                  # model B stores (money, digital, time, borrowing)
hours_a = H[0]
hours_b = H[0][to_model_b]
print("same text, model A:", hours_a, "model B:", hours_b)
print("cosine across models:", round(cosine_demo(hours_a, hours_b), 3))
```

```text
same text, model A: [0.9 0.4 0.  0. ] model B: [0.  0.  0.9 0.4]
cosine across models: 0.0
```

The *same* text scores 0 against itself across models. Real models differ in far less obvious ways, but the rule is the same: embed queries and documents with **the same model**, and re-embed everything if you change models.

### Step 7 -- exact vs approximate nearest-neighbour search
For a few thousand items, the matrix product of Step 5 (**exact** or *brute-force* search) is fast enough; you do not need a vector database. For millions of vectors, comparing the query with every one is too slow, so vector databases use **approximate nearest-neighbour (ANN)** indexes that look at only part of the data:

- **IVF** (inverted file): group the vectors into clusters in advance; at query time search only the few clusters whose centres are closest to the query;
- **HNSW** (hierarchical navigable small world): link each vector to some near neighbours in a graph, then walk the graph towards the query.

The notebook builds a tiny IVF-style search on 3000 synthetic random vectors (16 numbers each, in 30 groups), using scikit-learn's `KMeans` to make the clusters. **Recall@10** is the fraction of the true 10 nearest neighbours that the approximate search finds.

```python
rng = np.random.default_rng(0)
centres = rng.normal(size=(30, 16))
V = normalise(centres[rng.integers(0, 30, 3000)] + 0.5 * rng.normal(size=(3000, 16)))
queries = normalise(V[rng.integers(0, 3000, 50)] + 0.1 * rng.normal(size=(50, 16)))
km = KMeans(n_clusters=30, n_init=1, random_state=0).fit(V)

print("clusters searched | recall@10 | share of vectors compared")
for probe in [1, 3, 10]:
    recalls, scanned = [], []
    for q in queries:
        exact = set(np.argsort(-(V @ q))[:10])
        nearest_clusters = np.argsort(-(km.cluster_centers_ @ q))[:probe]
        candidates = np.where(np.isin(km.labels_, nearest_clusters))[0]
        found = set(candidates[np.argsort(-(V[candidates] @ q))[:10]])
        recalls.append(len(exact & found) / 10)
        scanned.append(len(candidates) / len(V))
    print(f"{probe:17} | {np.mean(recalls):9.3f} | {np.mean(scanned):.3f}")
```

```text
clusters searched | recall@10 | share of vectors compared
                1 |     0.966 | 0.039
                3 |     1.000 | 0.106
               10 |     1.000 | 0.338
```

Searching 1 of 30 clusters compared only about 4% of the vectors and found 96.6% of the true neighbours; searching 3 found all of them on this easy synthetic data, at more cost. That is the **accuracy-for-speed trade** of every ANN index; real data is usually less tidy, so the trade must be measured.

Tools that provide such indexes include FAISS (a library), Chroma (an embedded database) and pgvector (an extension for the PostgreSQL database) -- named only as examples at the time of writing (2026); check current options. Their features change; exact vs approximate, recall vs speed and "one model for queries and documents" do not.

## Exercises
Do these in the notebook. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, you have not run your own cell yet, or your cell did not create that name. When your answer is right, the check prints `Correct!`.

### Warm-up
**Cosine similarity.** Write `cosine(a, b)` with numpy. Raise `ValueError` if either vector has length 0 (a zero vector has no direction), otherwise return the dot product divided by the product of the lengths, as a Python `float`. The check compares your result with scikit-learn's `cosine_similarity` to 1e-9 on three pairs.

### Practice
**Top-k ranking.** Write `top_k(query_vec, matrix, k)` that returns a list of the `k` row indices with the highest cosine similarity to the query, highest first (ties: lower index first, `kind="stable"`). It must also handle three edge cases that the worked example did not: return `[]` when `k` is 0 or negative, return `[]` when the query vector has length 0 (all zeros, for example a query whose words are all unknown), and return all rows, still highest first, when `k` is larger than the number of rows. The check runs three queries against the FAQ's TF-IDF matrix, compares with a brute-force reference, and then tests the edge cases.

### Challenge
**A mini vector index.** Write a class `MiniIndex` with `add(ids, vectors)`, which stores ids and *normalised* vectors and can be called several times, and `search(vector, k)`, which returns `(id, score)` pairs, highest score first. An empty index returns `[]`. The check compares with brute force, adds the FAQ in two batches, and searches an empty index.

## Common mistakes

### Expecting TF-IDF to understand meaning
**What happens:** a search for "car" misses every document that says "automobile". **Why:** TF-IDF has one number per word; different words never match, however similar their meaning. **Fix:** use TF-IDF where exact words matter (codes, names, short keyword queries) and a learned embedding model when meaning matters -- or combine both.

### Forgetting to normalise
**What happens:** you rank by plain dot product and long documents always win. **Why:** the dot product grows with vector length; only after normalising to length 1 is it the cosine. **Fix:** normalise stored vectors and queries once, then use the dot product (Step 5).

### Mixing vectors from two models
**What happens:** after switching to a new embedding model for queries, results become nonsense. **Why:** each model has its own coordinate system (Step 6). **Fix:** embed queries and documents with the same model and version, store the model name with the vectors, and re-embed everything when you change models.

### Installing a vector database too early
**What happens:** you set up a server for a few hundred documents. **Why:** a vector database helps with millions of vectors, updates and filtering; a numpy matrix searches thousands in well under a second. **Fix:** start with exact search in numpy; move to an index when you measure that it is too slow.

### Treating "most similar" as "correct"
**What happens:** the top result is shown as the answer, but it is only about the same topic (like "children" ranking third in Step 3). **Why:** similarity measures closeness, not truth or relevance to the exact question. **Fix:** show several results, evaluate on real questions (recall@k, lesson M06-L04), and let the reader or a later step check.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Why does TF-IDF give "car" and "automobile" a similarity of zero?

- **A.** because the two words have different lengths
- **B.** because TF-IDF matches words, and the two texts share no word
- **C.** because TF-IDF removes all nouns
- **D.** because cosine similarity cannot handle text

<details><summary>Show answer</summary>

**Answer:** B. because TF-IDF matches words, and the two texts share no word

Each TF-IDF number belongs to one vocabulary word. "car" and "automobile" are different words, so their vectors have no non-zero position in common and the dot product is 0. Learned embeddings place synonyms close together.

</details>

**Question 2.** What does this code print?

```python
import numpy as np
a = np.array([1.0, 0.0])
b = np.array([1.0, 1.0])
print(round(float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b))), 3))
```

<details><summary>Show answer</summary>

**Answer:** `0.707`

The dot product is 1; the lengths are 1 and the square root of 2 (about 1.414); 1 / 1.414 is about 0.707. The arrows are 45 degrees apart.

</details>

**Question 3.** True or false: after normalising all vectors to length 1, ranking by cosine similarity and ranking by Euclidean distance give the same order.

<details><summary>Show answer</summary>

**Answer:** True

For length-1 vectors, distance squared = 2 - 2 x cosine, so a higher cosine always means a smaller distance (Step 5).

</details>

**Question 4.** What does an approximate nearest-neighbour (ANN) index give up in exchange for speed?

- **A.** the ability to store ids
- **B.** a guarantee of finding the true nearest neighbours every time
- **C.** the use of vectors
- **D.** the ability to add new items

<details><summary>Show answer</summary>

**Answer:** B. a guarantee of finding the true nearest neighbours every time

An ANN index compares the query with only part of the data, so it may miss some true neighbours (recall below 1). In Step 7, searching 1 of 30 clusters compared only about 4% of the vectors, but recall@10 was below 1.

</details>

**Question 5.** Your documents were embedded with model A. Can you search them with a query embedded by a different model B?

- **A.** yes, all embedding models use the same coordinates
- **B.** yes, if both vectors have the same length
- **C.** no: each model has its own coordinate system, so embed the query with model A
- **D.** only if you use Euclidean distance

<details><summary>Show answer</summary>

**Answer:** C. no: each model has its own coordinate system, so embed the query with model A

Each model learns its own space; position 3 in model A means something different from position 3 in model B (Step 6). Even with the same number of dimensions the comparison is meaningless.

</details>


## Go deeper
- [Feature extraction (scikit-learn user guide)](https://scikit-learn.org/stable/modules/feature_extraction.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause. The text feature extraction part explains bag-of-words, `TfidfVectorizer` and its options (stop words, n-grams) in more depth than Step 4. It is a reference page and long; jump to the text section.
- [Nearest Neighbors (scikit-learn user guide)](https://scikit-learn.org/stable/modules/neighbors.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause. Covers exact nearest-neighbour search (brute force, ball tree, KD tree) and the metrics behind `NearestNeighbors`. It does not cover the approximate indexes (IVF, HNSW) used by vector databases.
- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) -- NumPy Developers; free public documentation, no account needed; we only link to it. A refresher on arrays, shapes, broadcasting and matrix products, which is everything Steps 3 and 5 use.
