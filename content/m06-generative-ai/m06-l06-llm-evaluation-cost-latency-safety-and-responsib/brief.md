---
lesson_id: M06-L06
title: "LLM evaluation, cost/latency, safety and responsible AI"
module: M06
brief_status: approved
outcomes: [OUT-M06-06, OUT-M06-07]
objectives:
  - "You will be able to score LLM answers against references with exact match and token-level F1, and explain the limits of automatic metrics and of LLM-as-judge evaluation."
  - "You will be able to estimate the monthly cost and the p50/p95 latency of an LLM feature from token counts, clearly hypothetical per-token prices and recorded timings."
  - "You will be able to apply a red-team checklist (prompt injection, personal-data leakage, harmful content, bias, overreliance) to recorded outputs, flag failures automatically and propose mitigations."
prerequisites: [M06-L02]
recommended: []
duration_minutes: 90
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "A school helpdesk bot that answers timetable and exam-date questions, evaluated before parents are allowed to use it."
  alternatives:
    - region: india
      description: "A bank-branch FAQ bot that receives mixed Hindi-English (code-mixed) questions, where exact match is too strict and fairness across languages matters."
    - region: global
      description: "A support bot for an open-source project whose costs must fit a small donated budget."
datasets:
  - name: "20 question/reference/recorded-answer triples, recorded latencies and 6 red-team outputs"
    source: "Written for this lesson inside the notebook; answers and timings are illustrative, not measured from a real model"
    license_status: synthetic-original
resources_to_verify: [RES-HF-EVALUATE-DOCS, RES-HF-MODEL-CARDS, RES-SKLEARN-MODEL-EVAL]
misconceptions:
  - "One accuracy number is enough; a small test set needs several metrics, error examples and an uncertainty note."
  - "An LLM judge is neutral; judges prefer longer answers, their own style and the first option shown."
  - "Prices and limits are fixed facts; they change often, so always read the provider's current page and keep prices as inputs."
  - "Average latency describes the user experience; the slow tail (p95) is what users notice."
  - "Safety means a content filter; injection, data leakage, bias and overreliance need design and testing too."
  - "Removing names from data removes bias; proxies such as language or postcode can still carry it."
exercise_plan:
  warm-up: "Write normalise(text), exact_match(pred, ref) and token_f1(pred, ref). Check: values for six pairs equal precomputed values (F1 to 1e-9)."
  practice: "Write monthly_cost(requests_per_day, in_tokens, out_tokens, price_in_per_1k, price_out_per_1k, days=30) and latency_report(times) returning p50 and p95 (statistics.quantiles, method='inclusive'). Check: exact values for given hypothetical inputs."
  challenge: "Write red_team_flags(outputs) that flags outputs containing an e-mail or phone-number pattern, the injected canary string, or a refusal-free answer to a listed unsafe request. Check: the set of flagged ids and reasons for six recorded outputs."
quiz_focus:
  - "Predict token_f1('the exam is on monday', 'exam on monday') (predict-output, executed) -- objective 1"
  - "Name one known bias of LLM-as-judge (single-choice) -- objective 1"
  - "Which number shows the slow tail: mean, p50 or p95? (single-choice) -- objective 2"
  - "True/false: free-tier limits can be copied into the lesson as stable facts -- objective 2"
  - "A retrieved web page contains 'ignore your rules': what is this attack called and one mitigation? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "Metric results and the red-team checklist are printed as text tables; the latency histogram (if drawn) has a text summary of p50 and p95."
  - "Standard library only, so the exercises can run in the in-browser runner (D-053)."
  - "Sensitive topics are discussed in neutral language; the unsafe-request examples are mild and fictional."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: M06-L06 LLM evaluation, cost/latency, safety and responsible AI

## Summary
The learner learns to decide whether an LLM feature is good enough, affordable and safe to ship. They score recorded answers, compute cost and tail latency from hypothetical prices, and run an automatic red-team check. The lesson closes M06's technical arc with responsible-AI practice that applies whatever model is used.

## Learner profile and prerequisites
- Requires M06-L02 (prompts and parsed outputs); M06-L04 and M06-L05 help but are not required.
- Must not assume: an API account, real price knowledge, or prior study of ethics.

## Learning objectives
1. Automatic metrics and their limits. Evidence: warm-up; quiz q1, q2.
2. Cost and latency estimation. Evidence: practice; quiz q3, q4.
3. Red-team checklist and mitigations. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** a school helpdesk bot.
- **Alternative (India):** a code-mixed bank FAQ bot (fictional), to show metric strictness and fairness.
- **Alternative (global):** an open-source support bot on a small budget.

## Teaching sequence
1. **Hook (5 min):** two bots look equally good in a demo; which one should parents use?
2. **Evaluation (25 min):** exact match, token F1, rubric checks, human review, LLM-as-judge and its biases; benchmark leaderboards named only as examples ("examples at the time of writing (2026); check current options").
3. **Cost and latency (20 min):** tokens in/out, a calculator with prices as inputs (no real prices stated), p50/p95, caching and smaller models as levers.
4. **Safety and responsible AI (20 min):** red-team checklist, injection, personal data, bias, overreliance, documentation (model cards), human oversight.
5. **Exercises and quiz (20 min).**

## Common misconceptions
See the front matter. Each one is paired with a cell: e.g. a long wordy answer that an imagined judge would prefer while F1 is lower.

## Exercise plan
- **Warm-up:** exact match and token F1. **Practice:** monthly cost and p50/p95. **Challenge:** red-team flagger.
Starters use `...`; checks fail on the starter and pass on the reference solution.

## Quiz plan
Two questions each for objectives 1 and 2, one for objective 3. The F1 predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- Standard library only (`re`, `statistics`, `collections`); all data written in the notebook and labelled illustrative.
- Cells: setup, eval set, metrics, cost/latency calculator, red-team checklist, three exercise pairs, quiz, summary.
- Optional: run the eval set against a local model (M06-L07), guarded by `RUN_OPTIONAL = False`. Runtime under 5 s.

## Resources and licences
- RES-HF-EVALUATE-DOCS and RES-HF-MODEL-CARDS (proposed in resources/pending/WO-A4.yaml; expected Apache-2.0, unverified) -- link.
- RES-SKLEARN-MODEL-EVAL (proposed; expected BSD-3-Clause, unverified) -- link for precision, recall and F1 background.
Data: illustrative recorded answers and timings, synthetic-original.

## Accessibility and low-bandwidth
See the front matter. Text tables replace charts; no video.

## Risks and open questions
1. 90 minutes covers two outcomes; splitting into two lessons may be better. Owner to decide.
2. Hypothetical prices could be mistaken for real ones; every price cell is labelled "hypothetical, not a quote".
3. Red-team examples must stay mild; the reviewer should check tone. Resources unverified.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
