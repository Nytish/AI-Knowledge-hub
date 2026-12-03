---
lesson_id: M06-L04
title: "Retrieval-augmented generation (RAG)"
module: M06
brief_status: approved
outcomes: [OUT-M06-03]
objectives:
  - "You will be able to explain the steps of a RAG pipeline (chunk, embed, retrieve, augment the prompt, generate, cite) and why it reduces but does not remove made-up answers."
  - "You will be able to implement chunking with overlap and TF-IDF retrieval over a small corpus, and assemble an augmented prompt that carries source ids."
  - "You will be able to evaluate retrieval with recall@k on a small question set and check that a template-based generator answers only from retrieved text or says 'I don't know'."
prerequisites: [M06-L03]
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "A question-answering helper for the (fictional) recycling and waste-collection handbook of a small town."
  alternatives:
    - region: india
      description: "A helper for a fictional municipal office that answers questions about birth-certificate and property-tax procedures from its own original notice board text."
    - region: global
      description: "A course handbook assistant that answers deadline questions and refuses questions the handbook does not cover."
datasets:
  - name: "Fictional town handbook (8 original paragraphs) and 8 questions with gold source ids"
    source: "Written for this lesson inside the notebook"
    license_status: synthetic-original
resources_to_verify: [RES-HF-COOKBOOK-ADVANCED-RAG, RES-SKLEARN-TFIDF]
misconceptions:
  - "RAG eliminates hallucination; the generator can still ignore or misread the retrieved text."
  - "Bigger chunks are always better; they dilute similarity and cost more tokens, while tiny chunks lose context."
  - "A wrong answer is always the generator's fault; often retrieval failed first, so retrieval is evaluated separately."
  - "A cited answer is a correct answer; citations must be checked against the source."
  - "Fine-tuning is the best way to add new facts; retrieval is usually cheaper and easier to update."
exercise_plan:
  warm-up: "Write chunk_text(text, size, overlap) on words. Check: exact chunks for a 25-word text with size 10, overlap 3; ValueError when overlap >= size."
  practice: "Write recall_at_k(retrieved_ids, gold_ids, k) and apply it to the 8 questions. Check: the per-question hits and the mean recall@1 and recall@3 equal precomputed values."
  challenge: "Write answer(question) that retrieves the top chunk, returns 'According to [doc-id]: <best sentence>' when the similarity is above a threshold, else \"I don't know\". Check: three answerable questions cite the gold doc; one off-topic question returns \"I don't know\"."
quiz_focus:
  - "Order the RAG steps (ordering question) -- objective 1"
  - "True/false: with RAG a model can no longer make things up -- objective 1"
  - "Predict the number of chunks for 25 words, size 10, overlap 3 (predict-output, executed) -- objective 2"
  - "Retrieval returns the wrong paragraph: which metric shows it? (single-choice) -- objective 3"
  - "What should the system do when no chunk is similar enough? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, scikit-learn]
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
  - "The pipeline diagram has a step-by-step text description and the same steps appear as numbered code sections."
  - "Retrieved chunks and scores are printed as text tables."
  - "No model download or key: the 'generator' is a transparent template, so the notebook runs offline."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: M06-L04 Retrieval-augmented generation (RAG)

## Summary
The learner builds a complete, inspectable RAG pipeline on CPU: chunking, TF-IDF retrieval, prompt assembly with source ids and a template-based generator that cites or abstains. Retrieval and answering are evaluated separately. Swapping in a real model is shown only in a guarded optional cell (D-051).

## Learner profile and prerequisites
- Requires M06-L03 (vectors, cosine similarity, top-k search) and M06-L02 is helpful for prompt templates.
- Must not assume: an API key, a vector-database server or any model download.

## Learning objectives
1. Explain the pipeline and its limits. Evidence: quiz q1, q2.
2. Chunking, retrieval, augmented prompt. Evidence: warm-up, worked example; quiz q3.
3. Evaluate retrieval and abstention. Evidence: practice, challenge; quiz q4, q5.

## Context examples
- **Primary (global):** a fictional town's recycling handbook.
- **Alternative (India):** a fictional municipal office notice board (original text, no real procedures claimed).
- **Alternative (global):** a course handbook assistant that must refuse off-topic questions.

## Teaching sequence
1. **Hook (5 min):** a model cannot know a town's new collection day; give it the handbook.
2. **Pipeline (10 min):** diagram of the six steps; what each one can get wrong.
3. **Worked example (25 min):** chunk, vectorise, retrieve top-k, build the prompt with `[doc-id]` tags, template generator, print the citation.
4. **Evaluation (10 min):** recall@k for retrieval; abstention threshold; tools such as LangChain or LlamaIndex named only as examples ("examples at the time of writing (2026); check current options").
5. **Exercises and quiz (25 min).**

## Common misconceptions
See the front matter. A worked failure case shows the right answer missing from top-1 but present in top-3, separating retrieval errors from generation errors.

## Exercise plan
- **Warm-up:** chunking with overlap. **Practice:** recall@k. **Challenge:** cited answer or abstain.
Starters use `...`; checks with hints fail on the starter and pass on the reference solution.

## Quiz plan
Two questions for objective 1, one for objective 2, two for objective 3. The chunk-count question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- numpy and scikit-learn; corpus and questions written in the notebook (synthetic-original).
- Cells: setup, corpus, chunking, retrieval, prompt assembly, template generator, evaluation, three exercise pairs, quiz, summary.
- Optional: send the assembled prompt to a local model (M06-L07), guarded by `RUN_OPTIONAL = False`. Runtime about 15 s.

## Resources and licences
- RES-HF-COOKBOOK-ADVANCED-RAG (proposed in resources/pending/WO-A4.yaml; expected Apache-2.0, unverified) -- link; it uses hosted models, so learners are told it is a further step, not required.
- RES-SKLEARN-TFIDF (proposed; scikit-learn docs, expected BSD-3-Clause, unverified) -- link.
Data: original fictional paragraphs, synthetic-original.

## Accessibility and low-bandwidth
See the front matter. Text-first; one SVG pipeline diagram under 30 KB.

## Risks and open questions
1. A template generator is not a language model; the lesson must say so and explain what a real generator adds and risks.
2. The abstention threshold is chosen on the same small set; the lesson flags this as optimistic.
3. Resources unverified; the cookbook page URL must be confirmed.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
