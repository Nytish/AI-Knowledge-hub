---
lesson_id: M06-L02
title: "Prompting: chain-of-thought and few-shot"
module: M06
brief_status: approved
outcomes: [OUT-M06-02]
objectives:
  - "You will be able to build zero-shot, few-shot and chain-of-thought prompts from a reusable template with role, task, examples and an explicit output format."
  - "You will be able to parse and validate a model's structured answer (an 'Answer:' line or JSON) and handle malformed responses without crashing."
  - "You will be able to compare prompt variants on a small labelled set using recorded responses, including majority voting over several sampled answers (self-consistency)."
prerequisites: [M06-L01]
recommended: []
duration_minutes: 60
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "Classifying short product reviews as positive, negative or mixed with a few labelled examples in the prompt."
  alternatives:
    - region: india
      description: "Routing railway passenger complaints (cleanliness, delay, refund, safety) to the right team, written as original example messages."
    - region: global
      description: "A two-step shop discount word problem where asking for step-by-step reasoning changes the final answer."
datasets:
  - name: "12 labelled review/complaint messages and illustrative recorded responses"
    source: "Written for this lesson inside the notebook; responses are hand-made illustrations, not real model outputs"
    license_status: synthetic-original
resources_to_verify: [RES-HF-LLM-COURSE, RES-HF-TRANSFORMERS-PROMPTING]
misconceptions:
  - "Chain-of-thought always helps; on simple tasks it can add cost and errors, and the written reasoning is not guaranteed to be the model's real process."
  - "More examples are always better; example choice, order and label balance matter, and long prompts cost more."
  - "The model always follows the requested format, so no parsing or validation is needed."
  - "A prompt that works on one example works in general; prompts must be tested on a set."
  - "Instructions inside user-provided text are harmless (prompt injection is introduced here and treated fully in M06-L06)."
exercise_plan:
  warm-up: "Write build_prompt(task, examples, query, style) for 'zero-shot', 'few-shot' and 'cot'. Check: exact string equality with expected prompts for three cases."
  practice: "Write parse_answer(text, labels) that returns the label from an 'Answer: X' line (case and spaces tolerated) or None for invalid text. Check: six messy responses including JSON and empty text."
  challenge: "Given recorded responses for two prompt variants on 6 items (5 sampled answers each), write majority_vote and accuracy, and return the better variant. Check: exact accuracies and variant name."
quiz_focus:
  - "Which part of a prompt fixes the output format? (single-choice) -- objective 1"
  - "Few-shot vs fine-tuning: what changes in the model? (single-choice; probes 'prompting retrains the model') -- objective 1"
  - "Predict the output of parse_answer on 'answer:  Positive.' (predict-output, executed) -- objective 2"
  - "True/false: chain-of-thought always improves accuracy -- objective 3"
  - "Majority vote of ['B','A','B','C','B'] (predict-output, executed) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "Prompts are shown as plain text blocks with each part (role, task, examples, format) labelled in words, not by colour."
  - "Standard library only, so the exercises can run in the in-browser runner (D-053)."
  - "Short sentences; each term (prompt, few-shot, chain-of-thought, self-consistency) is defined on first use."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: M06-L02 Prompting: chain-of-thought and few-shot

## Summary
The learner treats prompts as small programs: built from templates, parsed and validated, and tested on a labelled set. Chain-of-thought and few-shot prompting are taught as techniques to evaluate, not magic phrases. No live model is used; recorded illustrative responses make every result reproducible (D-051).

## Learner profile and prerequisites
- Requires M06-L01 (tokens, sampling, instruction-tuned models) and Python strings, lists and dicts.
- Must not assume: an API key, a paid account, or a running local model.

## Learning objectives
1. Build prompts from a template. Evidence: warm-up; quiz q1, q2.
2. Parse and validate structured answers. Evidence: practice; quiz q3.
3. Compare prompt variants with accuracy and self-consistency. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (global):** review sentiment with few-shot examples.
- **Alternative (India):** railway complaint routing, original messages.
- **Alternative (global):** a discount word problem to motivate chain-of-thought.

## Teaching sequence
1. **Hook (5 min):** the same question asked two ways gives two different (recorded) answers.
2. **Anatomy of a prompt (10 min):** role, task, context, examples, output format; zero-shot vs few-shot vs chain-of-thought.
3. **Worked example (20 min):** template function, a mock model that returns recorded responses (clearly labelled illustrative), parsing, accuracy on 6 items.
4. **Stable vs changing (5 min):** principles are stable; vendor prompt guides and "reasoning" model features change (examples only, "examples at the time of writing (2026); check current options").
5. **Exercises and quiz (20 min).**

## Common misconceptions
See the front matter. The worked example shows a variant where chain-of-thought lowers accuracy on an easy item, and a response that breaks the format.

## Exercise plan
- **Warm-up:** prompt builder (exact strings). **Practice:** robust answer parser. **Challenge:** majority vote and variant comparison.
Starter cells use `...`; `assert` checks with hints fail on the starter and pass on the reference solution.

## Quiz plan
Two questions for objective 1, one for objective 2, two for objective 3. Both predict-output questions are executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- Standard library only (`re`, `json`, `collections`); runtime under 5 s.
- Cells: setup, mock model with recorded responses, templates, parser, evaluation loop, three exercise pairs, quiz, summary.
- An optional cell sends the same prompts to a local model (see M06-L07), guarded by `RUN_OPTIONAL = False`; never executed in CI.

## Resources and licences
- RES-HF-LLM-COURSE (catalogue; Apache-2.0 per source repository; hosted URL not yet checked) -- link.
- RES-HF-TRANSFORMERS-PROMPTING (proposed in resources/pending/WO-A4.yaml; expected Apache-2.0, unverified) -- link.
Data: original messages and hand-made illustrative responses (synthetic-original); labelled as not real model output.

## Accessibility and low-bandwidth
See the front matter. Text only; no images are needed beyond one optional prompt-anatomy diagram with a text description.

## Risks and open questions
1. Recorded responses are illustrative; the lesson must say plainly that real models may behave differently. Confirm this is acceptable.
2. Research findings on chain-of-thought change fast; the lesson states only the stable lesson "test it on your data".
3. Resources unverified; verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
