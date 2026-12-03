---
project_id: PRJ-M06
tier: portfolio
title: RAG chatbot over a free textbook
prerequisites:
- M06-L01
- M06-L02
- M06-L03
- M06-L04
- M06-L05
- M06-L06
- M06-L07
- M03-L07
estimated_hours: 10
datasets:
- name: 16 original paragraphs about machine-learning ideas, written for this project and included in the notebook
  source: original (this project); CC BY-SA 4.0
  license_status: synthetic-original
public_demo: optional
approval:
  approved_by: null
  approved_on: null
---

# Project: RAG chatbot over a free textbook

The main path builds a single-turn question-answering assistant over 16 paragraphs: **retrieval plus a quoting template, no language model**. "Chatbot" here does not mean an LLM chat.

## Goal
Build a small assistant that answers questions **only from a textbook** and refuses when the book does not contain the answer. You build both halves of retrieval-augmented generation (RAG): a retriever (TF-IDF over chunks of sentences) and a generator (a template that quotes the best sentence and cites its source), then you measure them separately on dev and test questions, choose a refusal rule, and explain every failure. The graded path needs no API key and no model download, and runs on a CPU in seconds. Run it in Jupyter on your own computer (no account) or in Google Colab (a free Google account is needed). The aim is the engineering habits: grounding, citation, refusal, evaluation, honest limits. Plugging in a larger language model is an optional extension, not a requirement.

## What you will hand in
- Your notebook, with every milestone check showing `Correct!`.
- A short README or text cells: the text source and its licence, the kinds of question the assistant answers and must refuse, chunking choice, retrieval numbers, the refusal rule, the single test run with **source accuracy and answer accuracy**, an explanation of each failure, a chart with alt text (M03-L07), limits (wrong or missing answers are possible; not advice; why no personal data are stored).
- A public demo is optional: you may keep everything private and self-assess with the rubric. A local demo (a function or a small loop that asks questions in the terminal) is the main way to show the assistant.

## Data
The notebook contains a tiny "textbook" of 16 original paragraphs and 23 questions (12 dev, 11 test; 9 of the dev and 8 of the test questions are answered by the book, the others are not). This is deliberately small so you can see every step. The text was written for this project and is released under CC BY-SA 4.0. **The retrieval numbers are optimistic:** the questions were written by the author of the paragraphs and often reuse the book's own words (a question can share all its content words with one paragraph), so TF-IDF looks better here than it would with real users, who paraphrase.

**Your own version (stretch or main goal).** Replace the paragraphs with a free textbook of your choice: open the book's own page, read the licence, write down its exact name, version and the credit it requires. If the book has an open licence that allows sharing, you may include short passages with credit; if it is only free to read, do not copy it into a public repository, and let each user download their own copy. Write your own dev and test questions (include questions the book cannot answer). We have not verified the licence of any particular textbook for this project, so always read the live page.

## Steps
1. **Chunk the book** into whole-sentence chunks of at most 45 words with a one-sentence overlap.
2. **Build the retriever**: a TF-IDF vectoriser fitted on the chunks only, and a `retrieve(question, k)` function using cosine similarity.
3. **Measure it** on the dev questions the book can answer: hit@1, hit@3 and mean reciprocal rank. (hit@k is the same idea as recall@k in M06-L04; with one right paragraph per question they are equal.)
4. **Write the generator and the refusal rule**: quote the best sentence with `[source: ...]`; abstain when the top score is below a threshold; choose the threshold on all dev questions (answerable and not). **Two kinds of "correct":** *source accuracy* (the right paragraph is cited, or the system correctly refuses) and the stricter *answer accuracy* (the quoted sentence really answers the question, judged with the `GOLD` list in the notebook). Draw one chart of the decision (top score per dev question and the threshold) with a takeaway title and alt text with numbers (M03-L07).
5. **Test once and analyse failures**: report source accuracy, answerable accuracy, refusal rate and answer accuracy; explain each failure from the real words (wrong paragraph, word form, stop word, wrong sentence); name the closest call.
6. **Document honestly**: limits of the system (wrong or missing answers, not advice, no personal data stored) and a plan for your own corpus, including the licence. Add a small demo function `ask(question)`. An optional cell (off by default) shows where a learned embedding model or a language model would go.

## How it is assessed
See `rubric.yaml` (same folder): five criteria scored 0 to 3, 15 points in all, 9 or more passes. Self-assessment or optional peer review in GitHub Discussions. Open the starter in Colab: <https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/projects/PRJ-M06/starter.ipynb> (free; a Google account is needed for Colab only; `OWNER` is a placeholder until the repository exists). A complete reference solution, `reference-solution.ipynb`, sits in the same folder; look at it after you have tried each milestone.

## Privacy
Do not publish personal data. Public portfolios are optional; a private README plus screenshots is a valid alternative. Do not put real people's messages, e-mails or documents into the corpus or the question set, and never put a secret key in a notebook or repository.

## Stretch goals
- Use your own free textbook (after the licence check) and write 20 new questions, including some it cannot answer.
- Compare chunk sizes (for example 30, 45 and 90 words) on the dev questions only.
- Add a second retriever (word-pair features, or a learned embedding model behind `RUN_OPTIONAL`) and compare it with TF-IDF on the same dev questions.
- Let a language model write the answer from the retrieved chunks, tell it to use only those chunks, and measure how often it adds statements the chunks do not support. Prefer a model on your own computer (M06-L07). A hosted service may need an account and a key, may cost money, and receives your questions and passages; never put a key in the notebook, and keep it behind `RUN_OPTIONAL = False`.
