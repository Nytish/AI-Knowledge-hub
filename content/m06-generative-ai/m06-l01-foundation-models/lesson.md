---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M06-L01"
title: "Foundation models (GPT, Gemini, Llama)"
module: "M06"
objectives:
  - "You will be able to explain how a foundation model is pretrained to predict the next token and then adapted (instruction tuning, fine-tuning), and distinguish a base model from an instruction-tuned one."
  - "You will be able to compute next-token probabilities from logits with softmax and temperature, and sample a short text reproducibly with a fixed seed."
  - "You will be able to compare model options (hosted API vs open-weight) with a checklist of access, licence, data privacy, cost and context length, without relying on fast-changing claims."
duration_minutes: 60
difficulty: intermediate
prerequisites: ["M05B-L04"]
outcomes: ["OUT-M06-01"]
context_example: {region: global, description: "Phone keyboard autocomplete scaled up: a tiny next-word model built from ten original sentences shows the same 'predict the next token' idea that large models use."}
resources: ["RES-HF-LLM-COURSE", "RES-HF-MODEL-CARDS"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# Foundation models (GPT, Gemini, Llama)

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m06-generative-ai/m06-l01-foundation-models/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 60 minutes (less if you only read). Prerequisites: M05B-L04 (Transformer intuition) and numpy arrays.*

This lesson opens Module M06. Product names in generative AI change every few months, so the lesson keeps two things apart: **stable ideas** (tokens, next-token prediction, adaptation, sampling) that you will use for years, and **changing details** (which product, which version, what it costs) that you should always check yourself.

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser runner supports the Python standard library only. This lesson needs numpy, so use option 3.
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account), or download it and run it in Jupyter on your own computer (needs Python and numpy installed). It runs on any CPU in a few seconds and downloads nothing.

No API key, paid account or GPU is needed anywhere in this lesson.

## Learning goals
By the end of this lesson:
1. You will be able to explain how a foundation model is pretrained to predict the next token and then adapted (instruction tuning, fine-tuning), and distinguish a base model from an instruction-tuned one.
2. You will be able to compute next-token probabilities from logits with softmax and temperature, and sample a short text reproducibly with a fixed seed.
3. You will be able to compare model options (hosted API vs open-weight) with a checklist of access, licence, data privacy, cost and context length, without relying on fast-changing claims.

## Why it matters
When you type "see you in the" on a phone, the keyboard suggests "morning" or "evening". It has learned which word usually comes next. Now imagine the same idea trained not on your messages but on very large amounts of text, such as web pages, books and code, with a model of billions of numbers instead of a word list. That is, at its core, a **foundation model**: the kind of model behind chat assistants such as those built on GPT, Gemini, Claude or Llama (named here only as examples at the time of writing (2026); check current options).

Knowing how these models work explains their most important behaviours. They write fluent text because they predict likely tokens. They can also write fluent *false* text for exactly the same reason. They do not know about events after their training data was collected, unless a tool or a retrieval step (lesson M06-L04) gives them the information. And a setting such as "temperature" changes how random the answer is, not whether it is true.

You will also have to *choose* a model one day: for a project, a team or an organisation such as a public library that wants to summarise documents containing readers' personal data. Rankings and prices change monthly; good questions do not.

## Intuition first
A **token** is the unit of text a model reads and writes. It is often a whole word, sometimes a piece of a word or a punctuation mark. The program that splits text into tokens is the **tokeniser**. Tokens are not the same as words: a long or rare word may be split into several tokens, and the same sentence in Hindi or Tamil can need a different (often larger) number of tokens than in English, depending on the tokeniser. That matters because usage is often measured and limited in tokens.

A foundation model does one thing again and again: **given the tokens so far, give a probability for every possible next token.** Then one token is chosen, added to the text, and the step repeats.

![Five input tokens (the, moon, is, made, of) go into a model, which gives one score per possible next token; softmax turns the scores into probabilities: cheese 0.667, rock 0.333.](next-token.svg)

**Text description of the diagram.** On the left are five tokens: `the`, `moon`, `is`, `made`, `of`. An arrow leads to a box labelled "model", which outputs one score (a *logit*) for each possible next token. A second arrow labelled "softmax" leads to a bar chart: `cheese` has probability 0.667 and `rock` has probability 0.333. Below: sampling picks one token using these probabilities; the chosen token is added to the input and the step repeats.

The model is built in two stages:

1. **Pretraining.** The model reads a huge amount of text and is trained to predict the next token, over and over. It is *not* filling a database of facts. It learns patterns that make text likely. If a myth is common in the training text, the myth becomes likely.
2. **Adaptation.** The pretrained model (a **base model**) only continues text. To make it useful as an assistant it is trained further:
   - **fine-tuning** means more training on a smaller, chosen dataset;
   - **instruction tuning** is fine-tuning on examples of instructions paired with good answers, so the model follows requests;
   - **preference tuning** trains the model towards answers that people (or other models) ranked as better.

A model adapted this way is an **instruction-tuned** model. Most chat assistants are instruction-tuned models.

| Stable idea (learn it once) | Changing detail (check it each time) |
|---|---|
| Next-token prediction, tokens, softmax, temperature | Which model is "best" this month |
| Base vs instruction-tuned | Product names and versions |
| Hosted API vs open weights | Prices, free-tier limits, context lengths |
| Licences can restrict use | The exact terms of a given licence |

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what the code really printed.

The notebook's first code cell imports what these steps use: `import numpy as np` and `from collections import Counter, defaultdict`.

### Step 1 -- a tiny corpus and its tokens
A **corpus** is the training text. Ours is ten short sentences written for this lesson. We split on spaces, so one token is one word.

```python
corpus = [
    "the rain starts in the evening",
    "the market opens in the morning",
    "the bus leaves in the morning",
    "the rain stops in the morning",
    "the market closes in the evening",
    "the moon is made of cheese",
    "the moon is made of cheese",
    "the moon is made of rock",
    "the bus stops at the market",
    "the rain is heavy in the evening",
]
sentences = [s.split() for s in corpus]
vocabulary = sorted({w for s in sentences for w in s})
print("sentences:", len(sentences))
print("tokens:", sum(len(s) for s in sentences))
print("vocabulary size:", len(vocabulary))
```

```text
sentences: 10
tokens: 61
vocabulary size: 20
```

The **vocabulary** is the set of different tokens the model knows. Real models have vocabularies of tens of thousands of tokens or more.

### Step 2 -- count which token comes next
Our "pretraining" is counting: for every pair of neighbouring words (a *bigram*), count how often the second follows the first. `Counter` (from the `collections` module) counts things; `defaultdict(Counter)` gives every word its own counter.

```python
next_counts = defaultdict(Counter)
for s in sentences:
    for current, nxt in zip(s, s[1:]):
        next_counts[current][nxt] += 1

for word in ["moon", "is", "of"]:
    print(word, "->", dict(next_counts[word]))
```

```text
moon -> {'is': 3}
is -> {'made': 3, 'heavy': 1}
of -> {'cheese': 2, 'rock': 1}
```

The corpus contains the myth twice and the truth once. Counting cannot tell a myth from a fact. It only learns what is *frequent*.

### Step 3 -- logits and softmax
A neural model does not output counts. For each possible next token it outputs a **logit**: any real number, where higher means "more likely". **Softmax** turns logits into probabilities:

1. take `exp` of each logit (now every value is positive);
2. divide each by the total (now they add up to 1).

As a formula: `softmax(z)_i = exp(z_i) / sum_j exp(z_j)`. We use `log(count)` as logits, so softmax gives back the count proportions. Subtracting the largest logit first does not change the result, but it stops `exp` from overflowing on large logits.

```python
def softmax_demo(logits):
    z = np.asarray(logits, dtype=float)
    e = np.exp(z - z.max())          # subtract the max for numerical safety
    return e / e.sum()

model = {}
for word, counter in next_counts.items():
    options = list(counter)
    logits = np.log(np.array([counter[o] for o in options], dtype=float))
    model[word] = (options, logits)

options, logits = model["of"]
probs = softmax_demo(logits)
print("next token | logit | probability")
for o, l, p in zip(options, logits, probs):
    print(f"{o:10} | {l:5.3f} | {p:.3f}")
print("sum of probabilities:", round(float(probs.sum()), 6))
```

```text
next token | logit | probability
cheese     | 0.693 | 0.667
rock       | 0.000 | 0.333
sum of probabilities: 1.0
```

Our `model` is a dictionary: for each word, the list of possible next words and their logits.

### Step 4 -- temperature
**Temperature** `T` divides the logits before softmax: `softmax(logits / T)`. Below 1 it sharpens the distribution (the top token gets more likely); above 1 it flattens it.

```python
for T in [0.5, 1.0, 2.0]:
    p = softmax_demo(logits / T)
    print(f"T = {T}:", {o: round(float(x), 3) for o, x in zip(options, p)})
```

```text
T = 0.5: {'cheese': 0.8, 'rock': 0.2}
T = 1.0: {'cheese': 0.667, 'rock': 0.333}
T = 2.0: {'cheese': 0.586, 'rock': 0.414}
```

Many tools treat temperature 0 as "always take the top token" (**greedy decoding**). Dividing by 0 is impossible, so our functions require `T > 0`.

### Step 5 -- sampling with a fixed seed
To **sample** is to pick a token at random using the probabilities. A **seed** fixes the random-number generator, so the same seed gives the same choices every time.

```python
rng = np.random.default_rng(42)
picks = [options[rng.choice(len(options), p=probs)] for _ in range(10)]
print(picks)
print(Counter(picks))
```

```text
['rock', 'cheese', 'rock', 'rock', 'cheese', 'rock', 'rock', 'rock', 'cheese', 'cheese']
Counter({'rock': 6, 'cheese': 4})
```

With only ten draws, "rock" happened to come up more often than its probability of 0.333 suggests. That is what randomness looks like on small samples. Run it with the same seed and you get exactly this list again; change the seed and the list changes.

### Step 6 -- greedy text: deterministic is not correct
Greedy decoding always takes the most likely next token.

```python
def greedy_text(model, start, n):
    words = [start]
    for _ in range(n):
        if words[-1] not in model:      # no known next token: stop early
            break
        options, logits = model[words[-1]]
        words.append(options[int(np.argmax(logits))])
    return " ".join(words)

print(greedy_text(model, "moon", 5))
print(greedy_text(model, "the", 8))
```

```text
moon is made of cheese
the rain starts in the rain starts in the
```

The first line is fluent, confident and false, every single time. The second line shows another weakness of pure greedy decoding: it can loop. Real systems use larger models and smarter decoding, but the lesson holds: **temperature 0 makes the answer repeatable, not true.**

### Step 7 -- base model vs instruction-tuned model
Our counting model behaves like a base model: it continues text. Here is the difference with a chat-style request.

*Illustrative example, written by the lesson author -- not output from a real model.* Prompt: `Write a haiku about rain.`
- A **base model** may simply continue the pattern of a list of exercises: `Write a haiku about snow. Write a haiku about the sea. Write a haiku about ...`
- An **instruction-tuned model** answers the request with a short three-line poem.

### Step 8 -- choosing a model with stable criteria
There are two broad ways to use a foundation model:

- **Hosted API**: you send text over the internet to a provider's servers and get the answer back. No hardware needed; your data goes to the provider. Families such as GPT, Gemini and Claude are mainly offered this way (examples at the time of writing (2026); check current options).
- **Open weights**: you download the model's numbers (its *weights*) and run it on your own hardware. Families such as Llama, Mistral and Gemma publish open-weight models (examples at the time of writing (2026); check current options). "Open weights" is not the same as "open source": many such licences restrict some uses, so read the licence and the **model card** (a document that describes a model, its intended use, limits and licence).

Use this checklist instead of a ranking:

| Question | Why it matters |
|---|---|
| **Access**: hosted API or open weights? | Hosted needs no hardware; open weights need hardware but let data stay with you. |
| **Licence**: what may you do with it? | Some "open" licences forbid certain uses or very large deployments. |
| **Data privacy and retention**: where do prompts go, and how long are they kept? | Decisive for personal or confidential data. |
| **Cost**: per token, per hour of hardware, or free with limits? | Check the provider's current page; never rely on a number from a lesson or a blog post. |
| **Context length**: how many tokens fit in one request? | Long documents may not fit; some languages use more tokens for the same text. |

The notebook ends this section with an **optional** cell that shows how a small open model could be run with the `transformers` library. It is switched off (`RUN_OPTIONAL = False`) because it would download model weights; you do not need it.

## Exercises
Do these in the notebook. Each one has an automatic check that tells you if you are right. Replace every `...` with your answer, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, you have not run your own cell yet, or your cell did not create that name. If you see another error such as `TypeError`, a `...` is probably still in your code. When your answer is right, the check prints `Correct!`.

### Warm-up
**Softmax.** Write `softmax(logits)`: convert the input to a float numpy array, subtract its largest value, take `np.exp`, divide by the sum. The check compares your result with the plain formula to 1e-9, checks that all values are positive and add up to 1, and checks that `[1000, 1001]` does not give `nan` ("not a number", what you get when `exp` overflows).

### Practice
**Temperature and seeded sampling.** Write `next_token_probs(logits, temperature)`, which raises `ValueError` when `temperature <= 0` and otherwise returns `softmax(logits / temperature)`. Then write `sample_text(model, start, n, seed, temperature=1.0)`, which creates one random generator from the seed and adds up to `n` sampled words after `start`, stopping early if a word has no known next word. `greedy_text` from Step 6 has the same loop shape. The check tests that a lower temperature raises the top probability and that the same seed always gives the same text.

### Challenge
**Choose models from fictional model cards.** The notebook gives four *fictional* model cards, `Model A` to `Model D` (they describe no real product), with access, licence, context length, whether data leaves the machine, and how many days prompts are kept. Write `choose_models(cards, requirements)` that returns the names of the models that meet *every* requirement in a dictionary such as `{"data_must_stay_local": True, "min_context": 16000}`. A missing key means "no requirement". The check tries four sets of requirements, including the library's case: personal data that must stay local.

## Common mistakes

### Thinking the model looks answers up
**What happens:** you trust a fluent answer because it "must have come from somewhere". **Why:** a foundation model generates likely tokens; it does not query a fact database. Frequent-but-false text becomes likely text, as "the moon is made of cheese" showed. **Fix:** treat answers as drafts to check, and give the model trusted sources when facts matter (retrieval, lesson M06-L04).

### Expecting temperature 0 to make answers correct
**What happens:** you set temperature 0 and assume the answer is now reliable. **Why:** temperature only changes how random the choice is. Greedy decoding repeats the most likely continuation, right or wrong. **Fix:** use low temperature for repeatability, and check correctness separately (lesson M06-L06 covers evaluation).

### Treating tokens as words
**What happens:** you estimate a document's size or cost by counting words and run over a limit. **Why:** tokenisers split words into pieces; counts differ by language and by tokeniser. **Fix:** measure with the tokeniser of the model you use, and leave a safety margin.

### Assuming "open" means open source
**What happens:** you build a product on an open-weight model and later find that its licence restricts your use. **Why:** many open-weight licences have conditions (for example on use cases or scale). **Fix:** read the licence and the model card before you start, and record which licence applies.

### Forgetting the training cutoff
**What happens:** the model answers confidently about "the latest" version of something, but its information is old. **Why:** a model only learned from text collected before its training ended. **Fix:** supply current information yourself (in the prompt or through retrieval) and ask the model to rely on it.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** What does pretraining a foundation model optimise?

- **A.** predicting the next token on a very large amount of text
- **B.** storing facts in a database to look up later
- **C.** following users' instructions politely
- **D.** ranking web pages by quality

<details><summary>Show answer</summary>

**Answer:** A. predicting the next token on a very large amount of text

Pretraining trains the model to predict the next token. It does not build a lookup database: it generates likely tokens, which can be fluent but false (like "the moon is made of cheese"). Following instructions comes later, from instruction tuning.

</details>

**Question 2.** You type a chat instruction: "Summarise this paragraph in one sentence." Which kind of model is most likely to follow it reliably?

- **A.** a base model that has only been pretrained
- **B.** an instruction-tuned model
- **C.** any model, if the temperature is 0
- **D.** a bigram counting model

<details><summary>Show answer</summary>

**Answer:** B. an instruction-tuned model

Instruction tuning trains the model on instructions paired with good answers. A base model only continues text, so it may continue your instruction instead of following it. Temperature changes randomness, not this behaviour.

</details>

**Question 3.** What does this code print?

```python
import numpy as np
z = np.array([2.0, 1.0, 0.0])
p = np.exp(z) / np.exp(z).sum()
print(np.round(p, 2))
```

<details><summary>Show answer</summary>

**Answer:** `[0.67 0.24 0.09]`

exp(2), exp(1), exp(0) are about 7.39, 2.72 and 1; their sum is about 11.11; dividing gives about 0.67, 0.24 and 0.09.

</details>

**Question 4.** True or false: setting the temperature to 0 guarantees a correct answer.

<details><summary>Show answer</summary>

**Answer:** False

Temperature 0 (greedy decoding) only makes the choice (nearly) deterministic: always the most likely token. If the training text made a wrong continuation most likely, greedy decoding repeats it every time, as Step 6 showed.

</details>

**Question 5.** A clinic wants to summarise patient records, and the records must not leave its own computers. Which checklist item rules out a hosted API first?

- **A.** context length
- **B.** data privacy and retention
- **C.** cost per token
- **D.** the model's popularity

<details><summary>Show answer</summary>

**Answer:** B. data privacy and retention

With a hosted API the prompt, including the records, is sent to the provider. If data must stay local, that rules it out whatever the context length or cost. Popularity is not a checklist item.

</details>


## Go deeper
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) -- Hugging Face; free to read, no account needed for reading (some hands-on parts use a free Hugging Face account); course material under the Apache-2.0 licence according to its source repository. Chapter 1 explains transformers, pretraining and fine-tuning with more depth than this lesson. Its code examples download models, so run them only when you have the bandwidth.
- [Model Cards (Hugging Face Hub documentation)](https://huggingface.co/docs/hub/model-cards) -- Hugging Face; free public documentation, no account needed; Apache-2.0 according to the documentation's source repository. Explains what a model card contains (intended use, limits, licence, training data), which is exactly what you need for the checklist in Step 8.
