---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M06-L04"
title: "Retrieval-augmented generation (RAG)"
module: "M06"
objectives:
  - "You will be able to explain the steps of a RAG pipeline (chunk, embed, retrieve, augment the prompt, generate, cite) and why it reduces but does not remove made-up answers."
  - "You will be able to implement chunking with overlap and TF-IDF retrieval over a small corpus, and assemble an augmented prompt that carries source ids."
  - "You will be able to evaluate retrieval with recall@k on a small question set and check that a template-based generator answers only from retrieved text or says 'I don't know'."
duration_minutes: 75
difficulty: intermediate
prerequisites: ["M06-L03"]
outcomes: ["OUT-M06-03"]
context_example: {region: global, description: "A question-answering helper for the (fictional) recycling and waste-collection handbook of a small town."}
resources: ["RES-HF-COOKBOOK-ADVANCED-RAG", "RES-SKLEARN-TFIDF"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Retrieval-augmented generation (RAG)

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m06-generative-ai/m06-l04-retrieval-augmented-generation/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 75 minutes (less if you only read). Prerequisites: M06-L03 (vectors, cosine similarity, top-k search). M06-L02 (prompt templates) helps.*

**No language model is used in this lesson.** The "generator" is a transparent template that copies a sentence from the retrieved text. That keeps everything free, offline and reproducible, and it makes each step visible. The lesson says clearly where a real model would add something, and what new risks it brings.

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only. This lesson needs numpy and scikit-learn, so use option 3.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python, numpy and scikit-learn). It runs on any CPU in a few seconds and downloads nothing.

## Learning goals
By the end of this lesson:
1. You will be able to explain the steps of a RAG pipeline (chunk, embed, retrieve, augment the prompt, generate, cite) and why it reduces but does not remove made-up answers.
2. You will be able to implement chunking with overlap and TF-IDF retrieval over a small corpus, and assemble an augmented prompt that carries source ids.
3. You will be able to evaluate retrieval with recall@k on a small question set and check that a template-based generator answers only from retrieved text or says 'I don't know'.

## Why it matters
A small (fictional) town changed its rules last month: garden waste is now collected on Thursdays, not Fridays. A resident asks a chat assistant, "Which day is garden waste collected?" The model behind it was trained before the change and has never seen this town's handbook, so it either does not know or, worse, guesses fluently (lesson M06-L01).

**Retrieval-augmented generation (RAG)** solves this by *looking things up first*: find the handbook passages most relevant to the question, paste them into the prompt, and ask the model to answer only from them and to cite them. The same pattern powers help desks for a municipal office's notice board, assistants that answer from a course handbook and refuse what it does not cover, and search over company documents. It is usually cheaper and easier to update than retraining a model: change the handbook, and the answers change.

## Intuition first
Think of an open-book exam. A student who must answer from memory may misremember. A student allowed to look in the book first answers better -- if they find the right page, read it carefully, and say "the book does not cover this" when it does not. RAG gives a model the book.

![The RAG pipeline in two rows: in advance, 1 chunk and 2 embed into a vector index; for each question, 3 retrieve, 4 augment, 5 generate, 6 cite; a note says to evaluate retrieval separately from the answer.](rag-pipeline.svg)

**Text description of the diagram.** Two rows of boxes. The top row happens **in advance**: (1) **Chunk** -- cut the documents into small pieces, each keeping the id of its source; (2) **Embed** -- turn each chunk into a vector (lesson M06-L03); the vectors and ids go into a vector index. The bottom row happens **for each question**: (3) **Retrieve** -- find the top-k chunks most similar to the question; (4) **Augment** -- paste those chunks, with their ids, into the prompt; (5) **Generate** -- the model writes an answer from the prompt; (6) **Cite** -- the answer names its source ids, or says "I don't know". An arrow goes from the index to Retrieve. A note: evaluate retrieval (step 3) separately from the answer (steps 5 and 6).

What each step can get wrong:

| Step | Typical failure |
|---|---|
| Chunk | chunks too big (blurred similarity, many tokens) or too small (context lost) |
| Embed | the representation misses meaning (TF-IDF: synonyms, plural vs singular) |
| Retrieve | the right chunk is not in the top k |
| Augment | too many chunks, or the prompt does not say "answer only from the sources" |
| Generate | a real model ignores or misreads the sources -- it can still make things up |
| Cite | a citation that looks right but does not support the answer |

That is why RAG **reduces but does not remove** made-up answers.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what the code really printed.

The notebook's first code cell imports what these steps use: `re`, numpy (`np`) and, from scikit-learn, `TfidfVectorizer` and `cosine_similarity`. The handbook paragraphs and test questions are defined in the notebook too.

### Step 1 -- the knowledge source
The notebook stores the handbook as a dictionary of 8 paragraphs, `h1` to `h8` (collection days, glass, paper, plastic, electronics, the recycling centre, bulky waste, hazardous waste). Two of them:

```text
h1: Household waste is collected every Tuesday. From 1 March, garden waste is collected on Thursdays instead of Fridays. Put bins at the kerb before 7:00 on collection day and bring them back in by the evening.
h6: The recycling centre on Mill Road is open Wednesday to Saturday from 8:00 to 16:00. Residents can bring one car load per visit free of charge; larger loads cost 15 euros.
```

Each paragraph has 25 to 36 words.

### Step 2 -- chunking with overlap
A **chunk** is a small piece of a document that is retrieved on its own. **Overlap** repeats the last few words of one chunk at the start of the next, so a sentence cut at a border still appears whole in one of them. Each chunk keeps its paragraph's id.

```python
def chunk_words_demo(text, size, overlap):
    words = text.split()
    step = size - overlap
    chunks = []
    for start in range(0, len(words), step):
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= len(words):      # this chunk reached the end
            break
    return chunks

SIZE, OVERLAP = 16, 4
chunks = []           # (chunk_id, doc_id, text)
for doc_id, text in handbook.items():
    for n, piece in enumerate(chunk_words_demo(text, SIZE, OVERLAP)):
        chunks.append((f"{doc_id}#{n}", doc_id, piece))

print("number of chunks:", len(chunks))
for chunk_id, doc_id, piece in chunks[:3]:
    print(f"{chunk_id}: {piece}")
```

```text
number of chunks: 23
h1#0: Household waste is collected every Tuesday. From 1 March, garden waste is collected on Thursdays instead
h1#1: collected on Thursdays instead of Fridays. Put bins at the kerb before 7:00 on collection day
h1#2: 7:00 on collection day and bring them back in by the evening.
```

With size 16 and overlap 4, a new chunk starts every 12 words. "collected on Thursdays instead" ends `h1#0` and starts `h1#1`: that is the overlap. Real systems often chunk by tokens or by sentences and paragraphs; the idea is the same.

### Step 3 -- embed and retrieve
We embed every chunk as a TF-IDF vector and retrieve by cosine similarity (lesson M06-L03).

```python
vectorizer = TfidfVectorizer(stop_words="english")
chunk_matrix = vectorizer.fit_transform([text for _, _, text in chunks])

def retrieve(question, k):
    """Return the k most similar chunks as (chunk_id, doc_id, score, text), best first."""
    scores = cosine_similarity(vectorizer.transform([question]), chunk_matrix)[0]
    order = np.argsort(-scores, kind="stable")[:k]
    return [(chunks[i][0], chunks[i][1], float(scores[i]), chunks[i][2]) for i in order]

for chunk_id, doc_id, score, text in retrieve("Which day is garden waste collected?", 3):
    print(f"{chunk_id:5} {score:.3f}  {text}")
```

```text
h1#0  0.577  Household waste is collected every Tuesday. From 1 March, garden waste is collected on Thursdays instead
h1#1  0.310  collected on Thursdays instead of Fridays. Put bins at the kerb before 7:00 on collection day
h8#0  0.279  Paint, motor oil and garden chemicals are hazardous waste. Never pour them down the drain. A
```

The third result is about hazardous waste: it shares "garden" and "waste". Similar words are not the same as a relevant answer.

### Step 4 -- augment the prompt with source ids
The retrieved chunks go into the prompt, each tagged with its source id, together with clear instructions.

```python
def build_rag_prompt(question, hits):
    lines = [
        "Answer the question using only the sources below.",
        "Cite the source id in square brackets, like [h1].",
        "If the sources do not contain the answer, reply exactly: I don't know.",
        "",
        "Sources:",
    ]
    for chunk_id, doc_id, score, text in hits:
        lines.append(f"[{doc_id}] {text}")
    lines += ["", f"Question: {question}", "Answer:"]
    return "\n".join(lines)

rag_prompt = build_rag_prompt("Which day is garden waste collected?", retrieve("Which day is garden waste collected?", 2))
print(rag_prompt)
```

```text
Answer the question using only the sources below.
Cite the source id in square brackets, like [h1].
If the sources do not contain the answer, reply exactly: I don't know.

Sources:
[h1] Household waste is collected every Tuesday. From 1 March, garden waste is collected on Thursdays instead
[h1] collected on Thursdays instead of Fridays. Put bins at the kerb before 7:00 on collection day

Question: Which day is garden waste collected?
Answer:
```

Every chunk adds tokens to the prompt, so the number of chunks (k) is a trade between giving enough context and cost.

### Step 5 -- generate and cite (a template stands in for the model)
A real system would send `rag_prompt` to a language model. The notebook has an **optional** cell that does this for a model running on your own computer (lesson M06-L07); it is switched off (`RUN_OPTIONAL = False`). Here a transparent **template generator** picks the sentence of the source paragraph that is most similar to the question and cites it.

```python
def split_sentences(text):
    return [s for s in re.split(r"(?<=\.)\s+", text) if s]

def best_sentence(question, doc_id):
    sentences = split_sentences(handbook[doc_id])
    scores = cosine_similarity(vectorizer.transform([question]), vectorizer.transform(sentences))[0]
    return sentences[int(np.argmax(scores))]

q = "Which day is garden waste collected?"
top = retrieve(q, 1)[0]
print(f"According to [{top[1]}]: {best_sentence(q, top[1])}")
```

```text
According to [h1]: From 1 March, garden waste is collected on Thursdays instead of Fridays.
```

`re.split(r"(?<=\.)\s+", text)` splits after every full stop followed by spaces. The template can only copy, never invent, so it is a safe baseline. A real model can combine facts from several chunks and answer in natural language -- and can also add things that are not in the sources.

### Step 6 -- evaluate retrieval separately
A wrong final answer has two possible causes: retrieval never found the right paragraph, or the generator misused it. So we test retrieval on its own with 8 questions whose correct source (**gold id**) we know. **Recall@k** asks: is the gold source among the top k results?

```python
print("gold | top-3 retrieved doc ids     | gold in top-1? top-3?")
for question, gold_id in questions:
    ids = [doc_id for _, doc_id, _, _ in retrieve(question, 3)]
    print(f"{gold_id:4} | {str(ids):27} | {gold_id in ids[:1]!s:5} {gold_id in ids!s:5}")
```

```text
gold | top-3 retrieved doc ids     | gold in top-1? top-3?
h1   | ['h1', 'h1', 'h8']          | True  True 
h2   | ['h2', 'h1', 'h1']          | True  True 
h3   | ['h3', 'h3', 'h5']          | True  True 
h4   | ['h4', 'h4', 'h1']          | True  True 
h5   | ['h5', 'h1', 'h1']          | True  True 
h6   | ['h2', 'h6', 'h5']          | False True 
h7   | ['h5', 'h1', 'h1']          | False False
h8   | ['h8', 'h1', 'h1']          | True  True 
```

(`questions` is a list of `(question, gold_id)` pairs defined in the notebook, from "Which day is garden waste collected?" for `h1` to "Where can I throw away leftover paint?" for `h8`. `!s` prints `True`/`False` as text.) Two failures:

```text
When is the recycling centre open?
   h2#2  0.644  bin; take them to the recycling centre.
   h6#0  0.512  The recycling centre on Mill Road is open Wednesday to Saturday from 8:00 to 16:00. Residents
How do I get rid of an old sofa?
   h5#0  0.356  Old phones, chargers, batteries and small electrical appliances must not go in any bin. Bring them
   h1#0  0.000  Household waste is collected every Tuesday. From 1 March, garden waste is collected on Thursdays instead
```

- **Recycling centre:** the short chunk `h2#2` shares "recycling centre" and wins; the right paragraph `h6` is second. Recall@1 misses it, recall@3 finds it, so giving the generator 3 chunks would let it answer.
- **Sofa:** the handbook says "sofas". TF-IDF treats "sofa" and "sofas" as different words, and only "old" matches -- in the electronics paragraph. The right paragraph is not retrieved at all, and **no generator can fix that**. The fix is in retrieval: learned embeddings, word stemming (reducing words to a common form), or more test questions to find such gaps.

### Step 7 -- abstain when nothing is similar enough
If the best chunk is not similar enough, the honest answer is "I don't know". We set a **threshold** on the top score.

```python
THRESHOLD = 0.25
for q in ["Which day is garden waste collected?", "How do I renew my passport?", "Can I bring my dog to the library?"]:
    top = retrieve(q, 1)[0]
    decision = "answer" if top[2] >= THRESHOLD else "I don't know"
    print(f"{top[2]:.3f} -> {decision:12} | {q} (top source {top[1]})")
```

```text
0.577 -> answer       | Which day is garden waste collected? (top source h1)
0.000 -> I don't know | How do I renew my passport? (top source h1)
0.555 -> answer       | Can I bring my dog to the library? (top source h5)
```

The passport question is correctly refused. The dog question is off-topic too, but it shares "library" with `h5` and would get a confident answer with an irrelevant citation. A threshold helps, but it is not perfect -- and we chose it on the same tiny set we test on, which makes it look better than it would on new questions. A real generator, told to say "I don't know", can catch some of these cases, or can ignore the instruction.

Frameworks such as LangChain and LlamaIndex package these steps (examples at the time of writing (2026); check current options). Their APIs change often; the six steps and the habit of evaluating retrieval separately do not.

## Exercises
Do these in the notebook. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, you have not run your own cell yet, or your cell did not create that name. If you see another error, such as `TypeError: cannot unpack non-iterable ellipsis object`, a `...` is still in your code. When your answer is right, the check prints `Correct!`.

### Warm-up
**Chunking with overlap.** Write `chunk_text(text, size, overlap)` on words, as in Step 2, but raise `ValueError` when `overlap >= size` (otherwise the chunks would never move forward). The check splits a 25-word text with size 10 and overlap 3 and expects exactly four chunks, the last one being `w22 w23 w24 w25`.

### Practice
**Recall@k on the 8 questions.** Write `recall_at_k(retrieved_ids, gold_ids, k)`, the fraction of the gold ids found in the first `k` retrieved ids. Then compute it per question for k = 1 and k = 3, and the means `mean_recall_at_1` and `mean_recall_at_3`. Before you run the check, use the table in Step 6 to predict both means.

### Challenge
**Cite or abstain.** Write `answer(question, threshold=THRESHOLD)`: retrieve the top chunk; if its score is below the threshold return exactly `"I don't know"`; otherwise return `"According to [<doc id>]: <best sentence>"` using `best_sentence` from Step 5. The check asks three answerable questions, which must cite the right paragraph, and the passport question, which must be refused.

## Common mistakes

### Believing RAG removes hallucination
**What happens:** answers come with citations, so nobody checks them. **Why:** retrieval can return the wrong text (the sofa question), and a real generator can ignore or misread the right text. **Fix:** check a sample of answers against their sources, and evaluate retrieval and answers separately.

### Blaming the generator for every wrong answer
**What happens:** you rewrite the prompt again and again, but answers stay wrong. **Why:** often retrieval failed first: the right chunk was never in the prompt. **Fix:** measure recall@k on questions with known sources; fix retrieval (chunking, embeddings, k) before the prompt.

### Choosing chunks that are too big or too small
**What happens:** with huge chunks every question matches everything a little and prompts get long; with tiny chunks a fact is cut away from its context (the short chunk `h2#2` "take them to the recycling centre" won Step 6). **Why:** chunk size trades focus against context and cost. **Fix:** try a few sizes with overlap and compare recall@k on your questions.

### Treating a citation as proof
**What happens:** "According to [h5]" looks trustworthy, but h5 is about electronics, not dogs. **Why:** a citation only says where the text came from, not that it answers the question. **Fix:** check that the cited source really supports the answer; abstain below a threshold.

### Fine-tuning to add new facts
**What happens:** you retrain a model on the new handbook, and must retrain again at every rule change. **Why:** fine-tuning changes behaviour and style well, but it is a costly and unreliable way to store changing facts. **Fix:** keep facts in documents and retrieve them; update the documents when the rules change.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** Which order of RAG steps is correct?

- **A.** generate, retrieve, chunk, embed, augment, cite
- **B.** chunk, embed, retrieve, augment the prompt, generate, cite
- **C.** embed, generate, chunk, retrieve, cite, augment
- **D.** retrieve, chunk, generate, embed, augment, cite

<details><summary>Show answer</summary>

**Answer:** B. chunk, embed, retrieve, augment the prompt, generate, cite

Documents are chunked and embedded in advance; at question time the question is embedded, the most similar chunks are retrieved, pasted into the prompt (augment), the model generates an answer, and the answer cites the source ids.

</details>

**Question 2.** True or false: with RAG, a model can no longer make things up.

<details><summary>Show answer</summary>

**Answer:** False

RAG reduces made-up answers by supplying real text, but retrieval can return the wrong chunk (the sofa question), and a generator can still ignore or misread what it was given. Citations must be checked too.

</details>

**Question 3.** What does this code print?

```python
def chunk_words_demo(text, size, overlap):
    words = text.split()
    step = size - overlap
    chunks = []
    for start in range(0, len(words), step):
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
    return chunks

print(len(chunk_words_demo(" ".join(["w"] * 20), 8, 2)))
```

<details><summary>Show answer</summary>

**Answer:** `3`

The chunks start at word 0, 6 and 12 (every 8 - 2 = 6 words). The chunk starting at 12 reaches the last word (12 + 8 >= 20), so the loop stops: 3 chunks.

</details>

**Question 4.** For one question, the generator's answer is wrong, and the paragraph with the right answer was not among the retrieved chunks. Which measurement shows this?

- **A.** recall@k of the retrieval step
- **B.** the temperature of the generator
- **C.** the number of words in the answer
- **D.** the length of the prompt

<details><summary>Show answer</summary>

**Answer:** A. recall@k of the retrieval step

Recall@k checks whether the gold source is among the top k retrieved chunks. If it is not, the error is in retrieval, and changing the generator will not help. That is why retrieval is evaluated separately.

</details>

**Question 5.** No chunk is similar enough to the question (the top score is below the threshold). What should the system do?

- **A.** answer from the top chunk anyway
- **B.** say "I don't know" (or ask for more information)
- **C.** make up a plausible answer
- **D.** retrieve chunks at random

<details><summary>Show answer</summary>

**Answer:** B. say "I don't know" (or ask for more information)

If the sources do not support an answer, the honest response is to abstain. Answering anyway produces confident answers with irrelevant citations.

</details>


## Go deeper
- [Advanced RAG on Hugging Face documentation using LangChain (Open-Source AI Cookbook)](https://huggingface.co/learn/cookbook/advanced_rag) -- Hugging Face; free to read, no account needed to read; Apache-2.0 according to its source repository, and we only link to it. A further step, not required: a full RAG pipeline with learned embeddings, a vector index, re-ranking and evaluation. Running it needs large model downloads and extra libraries; reading it shows how each step of this lesson looks at real scale.
- [Feature extraction (scikit-learn user guide)](https://scikit-learn.org/stable/modules/feature_extraction.html) -- scikit-learn developers; free public documentation, no account needed; BSD-3-Clause. The text section explains `TfidfVectorizer` and options that matter for retrieval, such as stop words and n-grams.
