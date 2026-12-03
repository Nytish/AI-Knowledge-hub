---
lesson_id: M06-L01
title: "Foundation models (GPT, Gemini, Llama)"
module: M06
brief_status: approved
outcomes: [OUT-M06-01]
objectives:
  - "You will be able to explain how a foundation model is pretrained to predict the next token and then adapted (instruction tuning, fine-tuning), and distinguish a base model from an instruction-tuned one."
  - "You will be able to compute next-token probabilities from logits with softmax and temperature, and sample a short text reproducibly with a fixed seed."
  - "You will be able to compare model options (hosted API vs open-weight) with a checklist of access, licence, data privacy, cost and context length, without relying on fast-changing claims."
prerequisites: [M05B-L04]
recommended: []
duration_minutes: 60
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "Phone keyboard autocomplete scaled up: a tiny next-word model built from ten original sentences shows the same 'predict the next token' idea that large models use."
  alternatives:
    - region: india
      description: "A multilingual helpdesk that must answer in Hindi and Tamil: the same sentence costs different numbers of tokens in different languages, which affects cost and context length."
    - region: global
      description: "A public library choosing between a hosted API and an open-weight model to summarise documents that contain readers' personal data."
datasets:
  - name: "Tiny next-word corpus (about 10 original sentences)"
    source: "Written for this lesson inside the notebook"
    license_status: synthetic-original
resources_to_verify: [RES-HF-LLM-COURSE, RES-HF-MODEL-CARDS]
misconceptions:
  - "The model looks answers up in a database; in fact it generates likely tokens and can produce fluent but false text."
  - "The model knows events after its training cutoff unless a tool or retrieval step supplies them."
  - "Temperature 0 makes the answer correct; it only makes the choice (nearly) deterministic."
  - "Tokens are the same as words; tokenisers split words into pieces, and non-English text often needs more tokens."
  - "'Open' always means open source; many open-weight models have licences with use restrictions."
exercise_plan:
  warm-up: "Implement softmax(logits) with numpy. Check: output sums to 1, all values positive, matches a reference to 1e-9."
  practice: "Implement next_token_probs(logits, temperature) and sample_text(model, start, n, seed). Check: lower temperature raises the top probability; the same seed gives the same text."
  challenge: "Given four fictional model cards ('Model A'-'Model D': access, licence, context length, data retention), write choose_models(requirements) returning the names that satisfy all requirements. Check: exact list for three requirement sets."
quiz_focus:
  - "What does pretraining optimise? (single-choice; probes the 'database lookup' misconception) -- objective 1"
  - "Base vs instruction-tuned: which one follows a chat instruction reliably? (single-choice) -- objective 1"
  - "Predict the output of a softmax on [2.0, 1.0, 0.0] rounded to 2 decimals (predict-output, executed) -- objective 2"
  - "True/false: temperature 0 guarantees a correct answer -- objective 2"
  - "Which checklist item rules out a hosted API for private records? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy]
  colab_primer: false
  estimated_runtime_seconds: 10
accessibility:
  - "The 'token in, probability distribution out' diagram has a full text description and is repeated as a printed probability table."
  - "Model families are compared in a text table, not an image; no information is carried by colour alone."
  - "The notebook needs no download, account or API key and runs in seconds on any CPU."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: M06-L01 Foundation models (GPT, Gemini, Llama)

## Summary
The learner understands what a foundation model is: a large network pretrained to predict the next token and then adapted to follow instructions. A tiny numpy next-word model makes softmax, temperature and sampling concrete. The lesson opens M06 by separating stable concepts (tokens, pretraining, adaptation, sampling) from fast-changing products.

## Learner profile and prerequisites
- Requires M05B-L04 (Transformer intuition) and numpy arrays.
- Must not assume: a paid account, an API key, a GPU or any prior use of a chatbot API.

## Learning objectives
1. Pretraining vs adaptation, base vs instruction-tuned. Evidence: quiz q1, q2; challenge (reading model cards).
2. Softmax, temperature, seeded sampling. Evidence: warm-up, practice; quiz q3, q4.
3. Compare hosted vs open-weight options with a checklist. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** autocomplete scaled up, built from ten original sentences.
- **Alternative (India):** a Hindi/Tamil helpdesk, to show that token counts differ by language.
- **Alternative (global):** a library weighing a hosted API against an open-weight model for private documents.

## Teaching sequence
1. **Hook (5 min):** autocomplete on a phone; "what if the training text were most of the public web?"
2. **Intuition (10 min):** tokens, next-token prediction, pretraining, then instruction tuning and preference tuning; diagram with text description.
3. **Worked example (20 min):** bigram counts from the tiny corpus, softmax, temperature, seeded sampling.
4. **Model landscape (10 min):** families such as GPT, Gemini, Llama, Mistral, Gemma named only as examples ("examples at the time of writing (2026); check current options"); stable criteria (access, licence, privacy, context, cost) instead of rankings. No free-tier limits are stated.
5. **Exercises and quiz (15 min).**

## Common misconceptions
See the front matter. The lesson answers each with a runnable demonstration (e.g. temperature 0 still repeats a wrong bigram) or a short "Stable idea vs changing detail" box.

## Exercise plan
- **Warm-up:** softmax in numpy. **Practice:** temperature and seeded sampling. **Challenge:** filter fictional model cards by requirements.
Every exercise has a starter with `...` and an `assert` check with a hint; checks fail on the starter and pass on the reference solution.

## Quiz plan
Five questions: two for objective 1, two for objective 2, one for objective 3 (see `quiz_focus`). The softmax predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- numpy only; the corpus is written in the notebook (synthetic-original). No downloads, no API keys.
- Cells: setup, corpus and bigram counts, softmax and temperature, sampling, landscape table (markdown), three exercise pairs, quiz, summary.
- An optional cell showing how a real model would be called is guarded by `RUN_OPTIONAL = False` and never runs in CI (D-051). Runtime about 10 s.

## Resources and licences
- RES-HF-LLM-COURSE (catalogue; Apache-2.0 per source repository; hosted URL not yet checked) -- link, adaptation possible with attribution.
- RES-HF-MODEL-CARDS (proposed in resources/pending/WO-A4.yaml; expected Apache-2.0, unverified) -- link only until verified.
Dataset: tiny original corpus, synthetic-original.

## Accessibility and low-bandwidth
See the front matter. No video; one small SVG diagram (target under 30 KB); all model comparisons are plain text.

## Risks and open questions
1. Product names and features change quickly: every named tool carries "examples at the time of writing (2026); check current options" and the lesson teaches criteria, not rankings. Re-check at each release.
2. The title names GPT, Gemini and Llama; the lesson treats them as examples of families, not endorsements. Confirm this framing.
3. Both resources are unverified; they must be verified before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
