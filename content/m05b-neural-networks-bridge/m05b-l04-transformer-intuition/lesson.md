---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M05B-L04"
title: "Transformer intuition"
module: "M05B"
objectives:
  - "You will be able to compute scaled dot-product attention by hand in numpy for three toy token vectors: scores, softmax weights and the weighted sum of values."
  - "You will be able to explain the roles of queries, keys and values, why scores are divided by the square root of the dimension, and how a causal mask stops a token from looking ahead."
  - "You will be able to describe the parts of a transformer block (attention, positional information, feed-forward layer, residual connections) and how stacking them lets a language model predict the next token."
duration_minutes: 90
difficulty: advanced
prerequisites: ["M05B-L03"]
outcomes: ["OUT-M05B-04"]
context_example: {region: india, description: "The word 'bank' in 'the farmer took a loan from the bank' versus 'the farmer rested on the river bank': attention lets the same word take its meaning from its neighbours."}
resources: ["RES-HF-LLM-COURSE-HOW-TRANSFORMERS-WORK", "RES-NUMPY-MATMUL", "RES-PYTORCH-MULTIHEAD-ATTENTION"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Transformer intuition

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m05b-neural-networks-bridge/m05b-l04-transformer-intuition/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 90 minutes (less if you only read): about 5 for the hook, 20 for the intuition, 30 for the worked example, 15 for the formal details and 20 for the exercises and quiz. Prerequisites: M05B-L03 (embeddings, cosine and dot products); it also builds on M05B-L01 and M05B-L02.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produced. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser.** Not for this lesson. The in-browser runner is available for lessons that use only standard Python; this lesson needs numpy and matplotlib, so use option 3.
3. **Run the full notebook.** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python with numpy and matplotlib). It runs in a few seconds on a normal CPU. It needs no PyTorch, no GPU, no API key and no model download: all numbers are tiny and invented.

Reading works on a phone. Running the exercises is easier on a laptop or desktop computer.

### How a notebook works
A notebook is a page made of *cells*. A *code cell* contains Python. Click inside it and press *Shift + Enter* to run it; the result appears directly below. Run the cells in order from top to bottom, because later cells use names created in earlier ones. If things get confusing, restart and run everything again from the top (*Runtime* menu in Colab, *Kernel* menu in Jupyter).

## Learning goals
By the end of this lesson:
1. You will be able to compute scaled dot-product attention by hand in numpy for three toy token vectors: scores, softmax weights and the weighted sum of values.
2. You will be able to explain the roles of queries, keys and values, why scores are divided by the square root of the dimension, and how a causal mask stops a token from looking ahead.
3. You will be able to describe the parts of a transformer block (attention, positional information, feed-forward layer, residual connections) and how stacking them lets a language model predict the next token.

## Why it matters
Read these two sentences: "The farmer took a loan from the **bank**." "The farmer rested on the river **bank**." The word is the same, but a reader gives it two different meanings, and the neighbouring words tell which. The embeddings of M05B-L03 give *bank* one fixed vector, whatever the sentence. A model that builds language needs the word to take its meaning from its neighbours.

That mechanism is **attention**, and a stack of attention-based blocks is the **transformer**, the architecture behind today's large language models. Understanding it takes only the vectors, dot products and softmax you already know. By the end you will have computed attention with your own hands (and numpy) and built a miniature transformer block, with invented numbers and nothing downloaded. It prepares you for the generative-AI module (M06), where such models are used.

## Intuition first
Imagine a library. You walk in with a **query**: your question. Every book has a **key**: the label on its spine. You compare your question with every label; the better a label matches, the more of that book's **value** (its content) you read. You leave with a blend of the contents of the books, weighted by how well the labels matched.

In attention, *every token plays all three roles*. A **token** is a piece of text the model reads; for us a token is a word. From the embedding vector of each token, three small learned weight matrices make its query, its key and its value. Then, for each token:

1. **Scores:** compare its query with every token's key using the dot product (large when two vectors point the same way).
2. **Weights:** turn the scores into weights that are positive and sum to 1 (softmax), after dividing by `sqrt(d)` so the numbers stay moderate (more below).
3. **Output:** add up all the value vectors, each multiplied by its weight.

For *bank* in the loan sentence, the weights favour *loan*, so the output vector of *bank* becomes a blend that carries "financial" meaning. In the river sentence it carries "nature". The token has gathered what it needs from its neighbours.

![A vertical flow: token embeddings plus positions, then attention with a causal mask, then an add step that keeps the input (residual), then a feed-forward layer, then a second add step, and finally the last vector multiplied by Wo to give next-word scores.](transformer-block.svg)

**Text description of the diagram.** Six items from top to bottom: "token embeddings + positions", "attention (causal mask)", a plus circle, "feed-forward (per token)", a second plus circle, and "last vector x Wo = next-word scores". Solid arrows join them in that order. A dashed line leads from the top box around the left side to the first plus circle (the input is kept, so attention only *adds* to it), and another dashed line from the first plus circle to the second plus circle (the same for the feed-forward layer).

## Worked example
The notebook contains the same steps. The output under each block is what Python really printed (numpy 2.5.5).

### Step 1 -- toy tokens, queries, keys and values
Our four toy tokens have 4 invented numbers each, read loosely as *financial*, *nature*, *function word*, *noun*. The matrices `W_Q`, `W_K`, `W_V` are hand-made (in a real model they are learned). We start with the sentence "the loan bank".

```python
tokens = {'the':   [0.0, 0.0, 1.0, 0.0],
          'river': [0.0, 1.0, 0.0, 1.0],
          'loan':  [1.0, 0.0, 0.0, 1.0],
          'bank':  [0.5, 0.5, 0.0, 1.0]}     # 'bank' is half financial, half nature
W_Q = np.array([[2.0, 0.0], [0.0, 2.0], [0.0, 0.0], [0.0, 0.0]])
W_K = np.array([[1.0, 0.0], [0.0, 1.0], [0.0, 0.0], [0.0, 0.0]])
W_V = np.array([[1.0, 0.0], [0.0, 1.0], [0.0, 0.0], [0.0, 0.0]])

sentence = ['the', 'loan', 'bank']
X = np.array([tokens[w] for w in sentence])     # one row per token
Q, K, V = X @ W_Q, X @ W_K, X @ W_V
print('X', X.shape, '| Q', Q.shape, '| K', K.shape, '| V', V.shape)
print('queries:')
print(Q)
```

```text
X (3, 4) | Q (3, 2) | K (3, 2) | V (3, 2)
queries:
[[0. 0.]
 [2. 0.]
 [1. 1.]]
```

### Step 2 -- scores, scaling and softmax
`Q @ K.T` computes the dot product of every query with every key: shape (3, 2) @ (2, 3) gives (3, 3). Row *i*, column *j* is how well token *i*'s query matches token *j*'s key.

**Why divide by `sqrt(d)`?** For random vectors the typical size (spread) of a dot product grows like the square root of the number of entries `d`. Large scores would make the softmax almost "winner takes all". Dividing by `sqrt(d)` keeps the spread near 1, whatever `d` is:

```python
rng = np.random.default_rng(0)
for d in (4, 64, 1024):
    q = rng.normal(size=(5000, d))
    k = rng.normal(size=(5000, d))
    dots = (q * k).sum(axis=1)
    print(f'd = {d:4d}: spread of raw dot products {dots.std():6.2f} | after dividing by sqrt(d): {(dots / np.sqrt(d)).std():.2f}')
```

```text
d =    4: spread of raw dot products   2.00 | after dividing by sqrt(d): 1.00
d =   64: spread of raw dot products   8.03 | after dividing by sqrt(d): 1.00
d = 1024: spread of raw dot products  32.06 | after dividing by sqrt(d): 1.00
```

**Softmax** turns each row of scores into weights: `exp(score)` divided by the sum of the exponentials along the row. It must run along the **last axis** so that *each row* (each query token) sums to 1:

```python
d_k = K.shape[1]
scores = Q @ K.T / np.sqrt(d_k)
print('scaled scores (rows = query token, columns = key token):')
print(scores)
weights = np.exp(scores) / np.exp(scores).sum(axis=1, keepdims=True)
print('weights:')
print(weights)
print('row sums   :', weights.sum(axis=1))
print('column sums:', weights.sum(axis=0), '<- wrong axis: these do not sum to 1')
```

```text
scaled scores (rows = query token, columns = key token):
[[0.    0.    0.   ]
 [0.    1.414 0.707]
 [0.    0.707 0.707]]
weights:
[[0.333 0.333 0.333]
 [0.14  0.576 0.284]
 [0.198 0.401 0.401]]
row sums   : [1. 1. 1.]
column sums: [0.671 1.31  1.018] <- wrong axis: these do not sum to 1
```

This simple formula has a weakness for very large scores: `np.exp(1000)` is too big for a float and overflows to infinity, which turns the weights into `nan` (not a number). You will fix that in the warm-up.

### Step 3 -- the weighted sum, and two meanings of "bank"
The output is `weights @ V`: shape (3, 3) @ (3, 2) gives (3, 2).

```python
output = weights @ V
print('output shape', output.shape)
for name, row_w, row_o in zip(sentence, weights, output):
    print(f'{name:5s} attends with weights {np.round(row_w, 2)} -> new vector {np.round(row_o, 3)}')
```

```text
output shape (3, 2)
the   attends with weights [0.33 0.33 0.33] -> new vector [0.5   0.167]
loan  attends with weights [0.14 0.58 0.28] -> new vector [0.718 0.142]
bank  attends with weights [0.2 0.4 0.4] -> new vector [0.602 0.201]
```

(*The* attends equally to everything because its query is all zeros in this toy.) The notebook draws the weights as a heat map: a 3 x 3 grid with the token names on both axes and each weight printed in its cell. Now the same steps for both sentences:

```python
def tiny_attention(words):
    Xs = np.array([tokens[w] for w in words])
    q, k, v = Xs @ W_Q, Xs @ W_K, Xs @ W_V
    s = q @ k.T / np.sqrt(k.shape[1])
    w = np.exp(s) / np.exp(s).sum(axis=1, keepdims=True)
    return w @ v

for words in (['the', 'loan', 'bank'], ['the', 'river', 'bank']):
    out = tiny_attention(words)
    print(' '.join(words).ljust(16), '-> new vector for bank (financial, nature):', np.round(out[-1], 3))
```

```text
the loan bank    -> new vector for bank (financial, nature): [0.602 0.201]
the river bank   -> new vector for bank (financial, nature): [0.201 0.602]
```

The same word with the same starting vector ends up mostly financial in the loan sentence and mostly nature in the river sentence. Attention weights are **computed fresh for every input** from the queries and keys; they are not fixed rules.

### Step 4 -- the causal mask
A language model predicts the next token, so token *i* must not see tokens after it. Before the softmax, the forbidden scores are set to minus infinity, which makes their weights exactly 0:

```python
allowed = np.tril(np.ones((3, 3), dtype=bool))          # True where looking is allowed (on or below the diagonal)
print(allowed.astype(int))
masked_scores = np.where(allowed, scores, -np.inf)
masked = np.exp(masked_scores)                 # exp(-infinity) is exactly 0
masked = masked / masked.sum(axis=1, keepdims=True)
print(masked)
```

```text
[[1 0 0]
 [1 1 0]
 [1 1 1]]
[[1.    0.    0.   ]
 [0.196 0.804 0.   ]
 [0.198 0.401 0.401]]
```

The first token can only look at itself, so its output is exactly its own value vector.

### Step 5 -- attention alone ignores order
If we shuffle the input rows, attention returns the same output vectors, just shuffled: it sees a set of tokens, not a sequence. (This holds without a causal mask. A mask already makes position matter a little, because each token sees only the tokens before it, but it still cannot tell *how far* back a token is.) A **positional vector** added to each token embedding fixes that. A classic recipe uses sines and cosines of different frequencies (`sin(pos / 10000^(2i/d))` in the even slots, the cosine in the odd slots).

```python
def positions(n, d):
    p = np.zeros((n, d))
    for pos in range(n):
        for i in range(0, d, 2):
            angle = pos / 10000 ** (i / d)
            p[pos, i] = np.sin(angle)
            p[pos, i + 1] = np.cos(angle)
    return p

def plain_attention(E):                       # unmasked, same toy projection matrices
    q, k, v = E @ W_Q, E @ W_K, E @ W_V
    s = q @ k.T / np.sqrt(2)
    w = np.exp(s) / np.exp(s).sum(axis=1, keepdims=True)
    return w @ v

order = [2, 0, 1]                              # a shuffle of the three tokens
without_pos = plain_attention(X)
shuffled_without = plain_attention(X[order])
print('no positions: shuffled output = shuffled rows of the original output?', np.allclose(without_pos[order], shuffled_without))
Xp = X + positions(3, 4)
with_pos = plain_attention(Xp)
shuffled_with = plain_attention(X[order] + positions(3, 4))     # positions stay attached to the slots
print('with positions: same property?', np.allclose(with_pos[order], shuffled_with))
```

```text
no positions: shuffled output = shuffled rows of the original output? True
with positions: same property? False
```

### Formal detail: the transformer block
A **transformer block** applies, to a row of vectors (one per token):

1. positional information, added once at the start of the model;
2. **attention** (with the causal mask in language models), using learned matrices `W_Q`, `W_K`, `W_V`; real models run several **heads** in parallel, each with its own matrices, so each can look for a different pattern;
3. a **residual connection**: add the attention result to the block's input, so the block adds a *change* and keeps the original information, which also helps training;
4. a **feed-forward layer**: the same small network (layer, ReLU, layer) applied to each token separately;
5. a second residual connection.

Real blocks also rescale each vector (layer normalisation); our toy leaves out that and the multiple heads, to stay readable. Since each residual adds a result to its input, **every step keeps the input's shape**. Many blocks are stacked.

**Next-token prediction.** At the end, the last token's vector is multiplied by one more matrix to give one score per token of the vocabulary. The highest-scoring token (or a token sampled from the scores) is the prediction; it is appended to the text, and the process repeats. A language model is trained to predict the next token; it does not "understand" the way a person does, and it can be confidently wrong.

## Exercises
Do these in the notebook (Colab or Jupyter; the website's runner runs only standard Python). Each one has an automatic check. Replace every `...` with your answer, run your cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. A `NameError` means Python does not know one of the names: run your own cell first. When your answer is right, the check prints `Correct!`.

### Warm-up
**A numerically stable softmax.** Write `softmax(x)` for a numpy array `x`, along the last axis, so that each row becomes weights summing to 1. It must also work for huge scores such as 1000, where the naive formula overflows to `nan`.

### Practice
**Scaled dot-product attention with a causal mask.** Write `attention(Q, K, V, causal=False)` that returns `(output, weights)`, with `weights = softmax(Q K^T / sqrt(d))` and `output = weights @ V`. With `causal=True`, token *i* may only attend to tokens 0..*i*. The starter gives three toy 3 x 2 matrices. The check compares your weights and output with reference values and tests the mask.

### Challenge
**A toy transformer block that predicts the next word.** All weights are given (small, hand-chosen, *not learned*). Write `block(x, use_positions=True, causal=True)` that adds the positions, applies attention (with the scale and the mask), the first residual, the feed-forward layer and the second residual, returning the result and a dictionary of the steps. Then compute `logits` from the last row, set `next_word`, and see the check confirm that without positions and without the mask, shuffling the input rows only shuffles the output rows, while with positions it does not.

## Common mistakes

### Thinking attention weights are fixed rules
**What happens:** learners imagine a table saying "*bank* always looks at *loan*". **Why:** the weights come from the dot products of queries and keys, so they change with every input (Step 3: same word, different sentences, different results). **Fix:** remember that the *matrices* are learned, but the *weights* are computed on the fly.

### Believing a transformer reads words in order by itself
**What happens:** a model without positional information gives the same outputs, only shuffled, for a shuffled sentence (Step 5). **Why:** attention treats the input as an unordered set. (This holds without a causal mask. A mask already makes position matter a little, because each token sees only the tokens before it, but it still cannot tell *how far* back a token is.) **Fix:** add positional vectors to the embeddings.

### Applying softmax over the wrong axis
**What happens:** the weights of a query token do not sum to 1 (Step 2, column sums 0.671, 1.31, 1.018). **Why:** softmax ran down the columns instead of along each row. **Fix:** use the last axis, `axis=-1` (or `axis=1` for a 2-D array), with `keepdims=True` for the division.

### Thinking the model understands like a person
**What happens:** fluent output is mistaken for knowledge. **Why:** the model is trained to predict the next token from patterns in text; it can be confidently wrong. **Fix:** treat model output as a prediction to check.

### A softmax that overflows on large scores
**What happens:** huge scores give `inf` and then `nan`. **Why:** `np.exp` of a number around 1000 is too big for a float. **Fix:** make the numbers smaller *without changing the softmax result*; the warm-up asks you to find out how.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does this code print?

```python
import numpy as np
x = np.array([0.0, 0.0])
e = np.exp(x)
print(e / e.sum())
```

<details><summary>Show answer</summary>

**Answer:** `[0.5 0.5]`

Equal scores give equal weights, and softmax weights sum to 1, so two equal scores give 0.5 each.

</details>

**Question 2.** Q has shape (4, 8) and K has shape (4, 8). What is the shape of Q @ K.T?

- **A.** (8, 8)
- **B.** (4, 8)
- **C.** (4, 4)
- **D.** (8, 4)

<details><summary>Show answer</summary>

**Answer:** C. (4, 4)

K.T has shape (8, 4), so (4, 8) @ (8, 4) gives (4, 4): one score for every pair of a query token and a key token. The inner size 8 is summed away.

</details>

**Question 3.** Why are attention scores divided by the square root of the vector length d?

- **A.** To make the weights sum to 1.
- **B.** Dot products of longer vectors tend to be larger, which would push the softmax towards extreme, almost one-hot weights; dividing by sqrt(d) keeps the scores at a stable size.
- **C.** To remove the causal mask.
- **D.** To make the output shorter.

<details><summary>Show answer</summary>

**Answer:** B. Dot products of longer vectors tend to be larger, which would push the softmax towards extreme, almost one-hot weights; dividing by sqrt(d) keeps the scores at a stable size.

For random vectors the typical size of a dot product grows like sqrt(d). Without scaling, the softmax would become very sharp for large d. Making the weights sum to 1 is the softmax's job.

</details>

**Question 4.** With a causal mask, which tokens can token 3 (the third token) attend to?

- **A.** Tokens 3, 4, 5 and later ones.
- **B.** Only token 3.
- **C.** Tokens 1, 2 and 3.
- **D.** All tokens in the sentence.

<details><summary>Show answer</summary>

**Answer:** C. Tokens 1, 2 and 3.

A causal mask lets token i look at tokens 1..i only: the ones before it and itself, never the future. Otherwise the model could simply copy the next word it is asked to predict.

</details>

**Question 5.** Attention alone treats the input as an unordered set. What is positional information for?

- **A.** It makes the softmax faster.
- **B.** It lets the model know where each token sits in the sequence, so that word order can change the result.
- **C.** It replaces the feed-forward layer.
- **D.** It sets the causal mask.

<details><summary>Show answer</summary>

**Answer:** B. It lets the model know where each token sits in the sequence, so that word order can change the result.

Without positional vectors, shuffling the tokens only shuffles the outputs, so word order would be invisible (this is for attention without a causal mask; a mask gives position a small effect, but cannot tell how far back a token is). Adding a position-dependent vector to each token embedding breaks that symmetry.

</details>


## Go deeper
- [Hugging Face LLM Course, chapter 1: How do Transformers work?](https://huggingface.co/learn/llm-course/chapter1/4) -- Hugging Face; free to read, no account needed; the course repository is Apache-2.0 licensed. A friendly overview of what transformers are, how encoder and decoder models differ and what they are used for. It has little mathematics, so it complements this lesson.
- [NumPy reference: numpy.matmul](https://numpy.org/doc/stable/reference/generated/numpy.matmul.html) -- NumPy developers; free public documentation; BSD-3-Clause licence. The exact rules for the `@` operator used throughout this lesson, including shapes.
- [PyTorch documentation: torch.nn.MultiheadAttention](https://docs.pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html) -- PyTorch contributors; free public documentation; BSD-3-Clause licence. The library version of multi-head attention, for when you move from toy numbers to real models.

## Video
*(Optional. Added only when beta feedback shows a concept is hard to learn from text.)*
