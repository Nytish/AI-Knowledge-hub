---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M05B-L03"
title: "Embeddings"
module: "M05B"
objectives:
  - "You will be able to explain an embedding as a vector in which similar items lie close together and compute cosine similarity between vectors with numpy."
  - "You will be able to use nn.Embedding to look up vectors for integer IDs and show that the lookup equals a one-hot vector multiplied by the embedding table."
  - "You will be able to extract hidden-layer vectors from a trained digit network, find nearest neighbours by cosine similarity, and measure how often the nearest neighbour has the same label."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M05B-L02"]
outcomes: ["OUT-M05B-03"]
context_example: {region: india, description: "A grocery catalogue where items such as rice, wheat, mango and banana get small hand-made vectors, so similar items (grains, fruits) sit close together."}
resources: ["RES-PYTORCH-WORD-EMBEDDINGS", "RES-PYTORCH-NN-EMBEDDING", "RES-HF-LLM-COURSE-SEMANTIC-SEARCH"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Embeddings

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m05b-neural-networks-bridge/m05b-l03-embeddings/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read): about 5 for the hook, 15 for the intuition, 25 for the worked example, 10 for the formal details and 20 for the exercises and quiz. Prerequisites: M05B-L02 (training a network in PyTorch); it also uses vectors and dot products from M00-L03.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produced. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser.** Not for this lesson. The in-browser runner is available for lessons that use only standard Python; this lesson needs libraries (PyTorch, numpy, scikit-learn), so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account; PyTorch is already installed there), or download it and run it in Jupyter on your own computer (needs Python with torch, numpy, matplotlib and scikit-learn). It runs in well under a minute on a normal CPU. No GPU, API key, pre-trained model or download is needed.

Reading works on a phone. Running the exercises is easier on a laptop or desktop computer.

### How a notebook works
A notebook is a page made of *cells*. A *code cell* contains Python. Click inside it and press *Shift + Enter* to run it; the result appears directly below. Run the cells in order from top to bottom, because later cells use names created in earlier ones. If things get confusing, restart and run everything again from the top (*Runtime* menu in Colab, *Kernel* menu in Jupyter).

## Learning goals
By the end of this lesson:
1. You will be able to explain an embedding as a vector in which similar items lie close together and compute cosine similarity between vectors with numpy.
2. You will be able to use nn.Embedding to look up vectors for integer IDs and show that the lookup equals a one-hot vector multiplied by the embedding table.
3. You will be able to extract hidden-layer vectors from a trained digit network, find nearest neighbours by cosine similarity, and measure how often the nearest neighbour has the same label.

## Why it matters
Type "rice" into a shop's search box. You would like to see "basmati rice" and "wheat flour" too, but not "batteries". To a computer, "rice" is only a string of letters, and "rice" and "batteries" look as different as "rice" and "wheat". Recommendation systems ("people who liked this also liked ..."), search by meaning and language models all need a better representation: a few numbers per item such that *similar items get similar numbers*. That representation is an **embedding**.

Embeddings are also the doorway to the next lesson: a language model first turns every token (a word or piece of a word, see M05B-L04) into a vector, and attention (M05B-L04) then mixes those vectors.

## Intuition first
Picture every item as an **arrow** from the origin (a vector: a short list of numbers). Give rice and wheat arrows that point nearly the same way, and give batteries an arrow pointing somewhere else entirely. "Similar" now has a geometric meaning: the arrows point the same way.

**Cosine similarity** measures this. It is the cosine of the angle between two arrows: 1 when they point the same way, 0 at a right angle (unrelated), -1 when opposite. In words: *multiply the two vectors element by element and add (the dot product, M00-L03), then divide by the two arrow lengths.* Dividing by the lengths means that only the *direction* counts. A vector that is twice as long, say because a word is more frequent, still points the same way.

A tiny example: arrows `[1, 0]` and `[1, 1]` have dot product 1, lengths 1 and 1.414, so cosine 0.707 (an angle of 45 degrees).

Where do the numbers come from? Not from a dictionary. A network *learns* them: an **embedding table** has one row per item, starts with random numbers, and training changes the rows so that items that behave alike (get the same label, appear in the same contexts) end up with similar rows. A **one-hot vector** is the plain alternative: all zeros with one 1 at the item's position, so every item is equally far from every other and nothing similar can be shared. An embedding is **dense** (a few meaningful numbers) instead.

![A table with one row per item. A lookup of item 2 picks row 2. The same result comes from multiplying a one-hot row (0, 0, 1, 0, 0) by the table.](lookup-table.svg)

**Text description of the diagram.** On the left, a one-hot row with five boxes, `0 0 1 0 0`, times a table with five rows labelled item 0 to item 4 and three columns. An arrow shows that the single 1 selects row 2 of the table, which is the output: one vector of three numbers. A note under the picture says: lookup of ID 2 equals one-hot times table.

## Worked example
The notebook contains the same steps. The output under each block is what Python really printed.

### Step 1 -- a hand-made grocery table and cosine similarity
We invent three numbers per item for teaching (read the columns loosely as "grain-like", "fruit-like", "household-like"). They are **not learned**. To get all cosines at once: shrink each row to length 1, then multiply the table by its own transpose.

```python
items = ['rice', 'wheat', 'dal', 'mango', 'banana', 'apple', 'soap', 'batteries']
V = np.array([[0.9, 0.1, 0.0],    # rice
              [0.8, 0.2, 0.1],    # wheat
              [0.7, 0.0, 0.2],    # dal
              [0.1, 0.9, 0.3],    # mango
              [0.2, 0.8, 0.2],    # banana
              [0.1, 0.9, 0.1],    # apple
              [0.0, 0.1, 0.9],    # soap
              [0.1, 0.0, 1.0]])   # batteries
unit = V / np.linalg.norm(V, axis=1, keepdims=True)    # every row now has length 1
sims = unit @ unit.T                                   # all pairwise cosines
print('table shape', V.shape, '| similarity matrix shape', sims.shape)
print(' ' * 10 + ' '.join(f'{n[:6]:>6s}' for n in items))
for name, row in zip(items, sims):
    print(f'{name:10s}' + ' '.join(f'{v:6.2f}' for v in row))
order = np.argsort(-sims[0])[1:4]
print('closest to rice:', [(items[j], round(float(sims[0, j]), 3)) for j in order])
```

```text
table shape (8, 3) | similarity matrix shape (8, 8)
            rice  wheat    dal  mango banana  apple   soap batter
rice        1.00   0.98   0.96   0.21   0.34   0.22   0.01   0.10
wheat       0.98   1.00   0.96   0.37   0.48   0.36   0.15   0.22
dal         0.96   0.96   1.00   0.19   0.29   0.14   0.27   0.37
mango       0.21   0.37   0.19   1.00   0.99   0.98   0.42   0.32
banana      0.34   0.48   0.29   0.99   1.00   0.98   0.34   0.26
apple       0.22   0.36   0.14   0.98   0.98   1.00   0.22   0.12
soap        0.01   0.15   0.27   0.42   0.34   0.22   1.00   0.99
batteries   0.10   0.22   0.37   0.32   0.26   0.12   0.99   1.00
closest to rice: [('wheat', 0.984), ('dal', 0.956), ('banana', 0.338)]
```

Grains are near grains, fruits near fruits, household goods near household goods. **Why direction, not distance?** A vector three times as long points the same way:

```python
a = np.array([1.0, 2.0, 0.5])
b = 3 * a                                   # same direction, three times as long
print('straight-line distance between a and b:', round(float(np.linalg.norm(a - b)), 3))
ua, ub = a / np.linalg.norm(a), b / np.linalg.norm(b)
print('cosine similarity of a and b          :', round(float(ua @ ub), 3))
```

```text
straight-line distance between a and b: 4.583
cosine similarity of a and b          : 1.0
```

The notebook also draws the eight items on a 2-D map (squashed with PCA, a method that finds the two directions along which the points vary most, used here as a black box), with the item names written next to the points.

### Step 2 -- `nn.Embedding` is a lookup table
`nn.Embedding(n_items, size)` stores a table with one row per item ID, filled with **random numbers at the start**. Looking up IDs picks rows; it equals multiplying a one-hot matrix by the table, only much faster.

```python
torch.manual_seed(1)
table = nn.Embedding(6, 4)
ids = torch.tensor([1, 3])
rows = table(ids)                                            # lookup
onehots = torch.eye(6)[ids]                                  # rows of the identity matrix: shape (2, 6)
by_matrix = onehots @ table.weight                           # (2, 6) @ (6, 4)
print('table shape:', tuple(table.weight.shape), '| learnable numbers:', table.weight.numel())
print('lookup shape:', tuple(rows.shape))
print('same as one-hot times table:', torch.allclose(rows, by_matrix))
```

```text
table shape: (6, 4) | learnable numbers: 24
lookup shape: (2, 4)
same as one-hot times table: True
```

### Step 3 -- embeddings become meaningful through training
A random table means nothing. (`F` below is `torch.nn.functional`: the same operations as functions.) We train one on a toy task: guess the category (grain, fruit or household) of each of the 8 grocery items from its 4-number embedding alone. Below, "same" is the average cosine between items of the same category and "different" between items of different categories.

```python
category = torch.tensor([0, 0, 0, 1, 1, 1, 2, 2])
same = (category[:, None] == category[None, :])
off_diagonal = ~torch.eye(8, dtype=torch.bool)

def group_cosines(weight):
    u = F.normalize(weight, dim=1)
    c = u @ u.T
    return round(c[same & off_diagonal].mean().item(), 2), round(c[~same].mean().item(), 2)

torch.manual_seed(0)
emb = nn.Embedding(8, 4)
head = nn.Linear(4, 3)
opt = torch.optim.Adam(list(emb.parameters()) + list(head.parameters()), lr=0.05)
print('before training (same category, different category):', group_cosines(emb.weight.detach()))
for step in range(200):
    opt.zero_grad()
    loss = F.cross_entropy(head(emb(torch.arange(8))), category)
    loss.backward()
    opt.step()
print('after training  (same category, different category):', group_cosines(emb.weight.detach()))
print('final loss:', round(loss.item(), 4))
```

```text
before training (same category, different category): (-0.13, -0.02)
after training  (same category, different category): (0.7, -0.34)
final loss: 0.0002
```

Before training, the table is random: no difference between the two kinds of pairs. After 200 steps, items of the same category point the same way (0.70) and items of different categories point apart (-0.34). Nobody told the network that rice is like wheat; the embedding became the useful middle step of the task. Two warnings. The individual numbers inside a learned vector usually have **no human meaning**; only distances and directions do. And **each model has its own space**: vectors from two different models cannot be compared.

**Why not feed IDs as plain numbers?** Suppose products 1, 2 and 3 sell about 10, 50 and 12 units. A linear model that gets the ID as a number believes that product 2 lies *between* products 1 and 3. R-squared (1 is a perfect fit, 0 explains nothing):

```python
ids_np = np.array([1, 2, 3, 1, 2, 3, 1, 2, 3])
sales = np.array([10, 50, 12, 11, 49, 13, 9, 51, 11.0])
as_number = LinearRegression().fit(ids_np.reshape(-1, 1), sales)
as_onehot = LinearRegression().fit(np.eye(3)[ids_np - 1], sales)
print('R-squared, ID as a plain number:', round(as_number.score(ids_np.reshape(-1, 1), sales), 3))
print('R-squared, ID as one-hot       :', round(as_onehot.score(np.eye(3)[ids_np - 1], sales), 3))
```

```text
R-squared, ID as a plain number: 0.002
R-squared, ID as one-hot       : 0.998
```

### Step 4 -- embeddings from a digit network
Any hidden layer of a trained network is an embedding of its input: the numbers the network computes just before it decides. We train a small digit network (the loop of M05B-L02, with a 24-number hidden layer; this split and network differ from the exercise) and use the 24 numbers after the ReLU as the embedding of each test image.

```python
digits = load_digits()
X_all = (digits.data / 16.0).astype(np.float32)
y_all = digits.target
X_a, X_b, y_a, y_b = train_test_split(X_all, y_all, test_size=0.2, random_state=1, stratify=y_all)
Xa, Xb, ya, yb = map(torch.from_numpy, (X_a, X_b, y_a, y_b))

torch.manual_seed(0)
net = nn.Sequential(nn.Linear(64, 24), nn.ReLU(), nn.Linear(24, 10))
optimizer = torch.optim.Adam(net.parameters(), lr=0.01)
gen = torch.Generator().manual_seed(0)
for epoch in range(15):
    order_ = torch.randperm(len(Xa), generator=gen)
    for start in range(0, len(order_), 64):
        idx = order_[start:start + 64]
        optimizer.zero_grad()
        F.cross_entropy(net(Xa[idx]), ya[idx]).backward()
        optimizer.step()
net.eval()
with torch.no_grad():
    acc = (net(Xb).argmax(dim=1) == yb).float().mean().item()
    hidden = torch.relu(net[0](Xb)).numpy()     # first layer, then the ReLU
print('test accuracy:', round(acc, 4), '| embedding matrix shape:', hidden.shape)
```

```text
test accuracy: 0.9639 | embedding matrix shape: (360, 24)
```

For four test images, the three most similar *other* test images by cosine (true labels of the neighbours, with the cosine):

```python
unit_h = hidden / np.linalg.norm(hidden, axis=1, keepdims=True)
S = unit_h @ unit_h.T
np.fill_diagonal(S, -1.0)               # an image must not be its own neighbour
for q in range(4):
    best = np.argsort(-S[q])[:3]
    print(f'query label {y_b[q]}: neighbours', [(int(y_b[j]), round(float(S[q, j]), 3)) for j in best])
```

```text
query label 2: neighbours [(2, 0.986), (2, 0.984), (2, 0.978)]
query label 6: neighbours [(6, 0.991), (6, 0.986), (6, 0.986)]
query label 5: neighbours [(5, 0.984), (5, 0.979), (5, 0.977)]
query label 8: neighbours [(8, 0.989), (8, 0.988), (8, 0.974)]
```

These four are all right, but one query is only an anecdote: that is why the challenge measures the *share* over the whole test set. The notebook also plots all 360 test embeddings in 2-D with each point written as its digit, and has a switched-off cell that would load a pre-trained sentence-embedding model (it needs a download, so it never runs automatically).

### Formal detail
- Cosine similarity of vectors `a` and `b`: the dot product `a . b` divided by `|a| |b|`, where `|a|` is the length of `a`. Values lie between -1 and 1.
- Embeddings are trained together with the rest of the network. Word embeddings give every word a vector; sentence embeddings give a whole sentence one. Search by meaning stores the vectors of many documents and returns those closest in cosine to the query's vector.
- On this easy digits data, the raw 64 pixel values are also good for finding look-alike neighbours. Embeddings pay off when raw inputs have no natural distance, such as words, product IDs or users.

## Exercises
Do these in the notebook (Colab or Jupyter; PyTorch is needed, so the website's browser runner does not offer them). Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. A `NameError` means Python does not know one of the names: run your own cell first. When your answer is right, the check prints `Correct!`.

### Warm-up
**Write `cosine`.** Write `cosine(a, b)` for two numpy vectors of the same length (dot product divided by the product of the lengths). Then fill in `sim_tea_coffee` and `sim_tea_milk` for the invented vectors in the starter, and see which pair is more alike.

### Practice
**A lookup is a one-hot product.** After the seed line, create an embedding table for 5 items with 3 numbers each. Look up the vector for item ID 2 (`looked_up`, shape (1, 3)), build the one-hot row for ID 2 as floats (`one_hot`, shape (1, 5)), and compute `via_matrix`, the one-hot row multiplied by the table. The two results should be the same.

### Challenge
**How often is the nearest neighbour the same digit?** The starter trains the digit network of M05B-L02 for you (same seeds and split, a 32-number hidden layer) and keeps the 450 test images in `X_test_t`, `y_test_t`. Store in `embeddings` (numpy array, shape (450, 32)) the hidden-layer vectors after the ReLU for the test images, computed without recording gradients. Then, for every test image, find the other test image with the highest cosine similarity (an image is not its own neighbour) and store in `share` the fraction whose neighbour has the same label.

## Common mistakes

### Believing each dimension has a meaning
**What happens:** learners try to read "dimension 3 = sweetness" in a learned vector. **Why:** a network only needs the distances and directions to work; individual numbers are usually not interpretable. (Our grocery table was hand-made, with loosely labelled columns, to teach.) **Fix:** compare whole vectors, not single numbers.

### Using raw distance when lengths differ
**What happens:** two vectors that point the same way look "far apart" because one is longer (Step 1: distance 4.58 but cosine 1.0). **Why:** straight-line distance depends on length. **Fix:** use cosine similarity, or normalise vectors to length 1 first.

### Thinking `nn.Embedding` is a pre-trained dictionary
**What happens:** a new table is looked up and the results look like noise. **Why:** it starts with random numbers and only becomes meaningful through training (Step 3). **Fix:** train it with the rest of the network, or load pre-trained vectors on purpose.

### Comparing embeddings from different models
**What happens:** a vector from model A is compared with one from model B and the similarity is meaningless. **Why:** each model builds its own space, with its own directions. **Fix:** always compare vectors made by the same model.

### Feeding category IDs as plain numbers
**What happens:** a linear model treats product 2 as "between" 1 and 3 (R-squared 0.002 against 0.998 for one-hot in Step 3). **Why:** plain numbers imply order and distance. **Fix:** use one-hot vectors or an embedding.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
from sklearn.metrics.pairwise import cosine_similarity
print(float(cosine_similarity([[1.0, 0.0]], [[0.0, 1.0]])[0, 0]))
```

<details><summary>Show answer</summary>

**Answer:** `0.0`

The two arrows are at a right angle, so their dot product is 0 and the cosine similarity is 0: they are unrelated.

</details>

**Question 2.** Two vectors point the same way, but one is twice as long as the other. What is their cosine similarity?

- **A.** 0.5
- **B.** 2
- **C.** 0
- **D.** 1

<details><summary>Show answer</summary>

**Answer:** D. 1

Cosine similarity compares direction only. Doubling the length of a vector does not change its direction, so the cosine is 1.

</details>

**Question 3.** What does nn.Embedding(1000, 16) store?

- **A.** A fixed dictionary of 1000 pre-trained words.
- **B.** A table of 1000 rows with 16 learnable numbers each, which starts random and is trained with the network.
- **C.** One vector of 1000 numbers for each of 16 inputs.
- **D.** The cosine similarity of every pair of 1000 items.

<details><summary>Show answer</summary>

**Answer:** B. A table of 1000 rows with 16 learnable numbers each, which starts random and is trained with the network.

It is a lookup table with one 16-number row per item ID (16,000 numbers). It starts with random values and only becomes meaningful through training.

</details>

**Question 4.** Why is it a bad idea to feed product IDs 1, 2, 3 as plain numbers into a linear model?

- **A.** Numbers are too small for the model.
- **B.** The model treats the IDs as ordered and evenly spaced, implying order and distances that do not exist; one-hot or embeddings avoid this.
- **C.** Linear models cannot take integers.
- **D.** IDs must always be strings.

<details><summary>Show answer</summary>

**Answer:** B. The model treats the IDs as ordered and evenly spaced, implying order and distances that do not exist; one-hot or embeddings avoid this.

A plain number says product 2 is between 1 and 3, and that the step from 1 to 2 equals the step from 2 to 3. Categories have no such order, so give each ID its own vector (one-hot or an embedding).

</details>

**Question 5.** In the digit network, the nearest neighbour of an image of a 3 is an image of an 8. What might that say about the embedding?

- **A.** The labels are certainly wrong.
- **B.** The embedding is broken and should be thrown away.
- **C.** The network sees some 3s and 8s as look-alikes, so their vectors are close; that is a clue about where it may make mistakes.
- **D.** Cosine similarity cannot compare digits.

<details><summary>Show answer</summary>

**Answer:** C. The network sees some 3s and 8s as look-alikes, so their vectors are close; that is a clue about where it may make mistakes.

Embeddings reflect what the network finds similar. Neighbours with another label usually mean look-alike shapes, not an error in the data or the method; a few such cases are normal.

</details>


## Go deeper
- [PyTorch Tutorials: Word Embeddings: Encoding Lexical Semantics](https://docs.pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html) -- PyTorch contributors; free public documentation, no account needed; BSD-3-Clause licence. How `nn.Embedding` is used for words, with a small training example. It goes further than this lesson into language modelling.
- [PyTorch documentation: torch.nn.Embedding](https://docs.pytorch.org/docs/stable/generated/torch.nn.Embedding.html) -- PyTorch contributors; free public documentation; BSD-3-Clause licence. The reference page: arguments, shapes and the padding option.
- [Hugging Face LLM Course, chapter 5: Semantic search with FAISS](https://huggingface.co/learn/llm-course/chapter5/6) -- Hugging Face; free to read, no account needed; the course repository is Apache-2.0 licensed. Embedding documents and searching them by similarity, using pre-trained models that it downloads. We only link to it; it assumes more background than this lesson.
- Data credit: the Optical Recognition of Handwritten Digits data (scikit-learn `load_digits`), UCI Machine Learning Repository, CC BY 4.0, as bundled with scikit-learn (https://scikit-learn.org/stable/datasets/toy_dataset.html).

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
