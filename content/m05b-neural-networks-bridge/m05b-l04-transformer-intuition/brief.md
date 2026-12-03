---
lesson_id: M05B-L04
title: Transformer intuition
module: M05B
brief_status: approved
outcomes: [OUT-M05B-04]
objectives:
  - "You will be able to compute scaled dot-product attention by hand in numpy for three toy token vectors: scores, softmax weights and the weighted sum of values."
  - "You will be able to explain the roles of queries, keys and values, why scores are divided by the square root of the dimension, and how a causal mask stops a token from looking ahead."
  - "You will be able to describe the parts of a transformer block (attention, positional information, feed-forward layer, residual connections) and how stacking them lets a language model predict the next token."
prerequisites: [M05B-L03]
recommended: []
duration_minutes: 90
difficulty: advanced
context_examples:
  primary:
    region: india
    description: "The word 'bank' in 'the farmer took a loan from the bank' versus 'the farmer rested on the river bank': attention lets the same word take its meaning from its neighbours."
  alternatives:
    - region: global
      description: "A library search: your question (query) is matched against book labels (keys) and you read a blend of the matching books' contents (values)."
    - region: global
      description: "Phone keyboard next-word suggestions as everyday next-token prediction."
datasets:
  - name: "Hand-made toy token vectors (3-4 tokens x 2-4 dimensions)"
    source: "Written in the notebook; no tokenizer, no pre-trained model, no download."
    license_status: synthetic-original
resources_to_verify: [RES-HF-LLM-COURSE-HOW-TRANSFORMERS-WORK, RES-NUMPY-MATMUL, RES-PYTORCH-MULTIHEAD-ATTENTION]
misconceptions:
  - "Thinking attention weights are fixed rules; they are computed fresh for every input from learned query and key projections."
  - "Believing a transformer reads words in order by itself; without positional information, attention treats the input as an unordered set."
  - "Applying softmax over the wrong axis, so weights do not sum to 1 for each query token."
  - "Thinking the model 'understands' like a person; it is trained to predict the next token and can be confidently wrong."
  - "Writing a naive softmax that overflows on large scores; subtract the maximum first."
exercise_plan:
  warm-up: "Write a numerically stable softmax over the last axis. Check: rows sum to 1 within 1e-12, softmax([1000, 1000]) == [0.5, 0.5] with no nan, and softmax([0, ln 3]) == [0.25, 0.75] within 1e-12."
  practice: "Implement attention(Q, K, V, causal=False) = softmax(Q K^T / sqrt(d)) V for the given 3x2 toy matrices, with an optional causal mask. Check: weights rows sum to 1 within 1e-12; outputs and weights equal the reference within 1e-9; with causal=True all weights above the diagonal == 0 and the first output equals V[0] within 1e-12."
  challenge: "Assemble a one-block toy 'next-token predictor' from given small weight matrices: add positional vectors, apply causal attention, add the residual, apply a ReLU feed-forward layer, add the residual, then score the last position against a 4-word toy vocabulary. Check: every intermediate shape equals the input shape (residuals need it), the predicted next word equals the reference, and, for unmasked attention without positional vectors, permuting the input rows permutes the output rows the same way (np.allclose), while with positional vectors added it does not."
quiz_focus:
  - "Predict the output of softmax(np.array([0.0, 0.0])) (predict-output, executed) -- objective 1"
  - "Shapes: Q is (4, 8) and K is (4, 8); what is the shape of Q @ K.T? (single-choice) -- objective 1"
  - "Why divide scores by sqrt(d)? (single-choice) -- objective 2"
  - "With a causal mask, which tokens can token 3 attend to? (single-choice) -- objective 2"
  - "What is positional information for, given that attention alone ignores order? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, matplotlib]
  colab_primer: false
  estimated_runtime_seconds: 10
accessibility:
  - "Attention heat maps print the weight in every cell and have text descriptions; token labels are on both axes."
  - "The transformer-block diagram has a full text description listing each part in order."
  - "Query, key and value are introduced with the library analogy before any matrix notation; shapes are printed at each step."
  - "Reading works on a phone; running needs Colab or local Python (D-053); the notebook uses only numpy and matplotlib."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M05B-L04 Transformer intuition

## Summary
The learner computes attention by hand and gains a clear mental model of the transformer, the architecture behind large language models. It closes the bridge module and prepares the generative-AI module without downloading any model.

## Learner profile and prerequisites
- Knows embeddings and cosine/dot-product similarity (M05B-L03), networks and training (M05B-L01, L02), and matrix products (M00-L03, via the chain).
- Must not assume tokenizers, pre-trained models, GPUs or any paid API (D-051).

## Learning objectives
1. Attention by hand. Evidence: warm-up, practice; quiz q1, q2.
2. Q/K/V, scaling, causal mask. Evidence: practice (mask), challenge (permutation); quiz q3, q4.
3. Transformer block and next-token prediction. Evidence: challenge (toy block); quiz q5.

## Context examples
- **Primary (India):** the two meanings of "bank" in loan and river sentences.
- **Alternatives (global):** library search analogy for Q/K/V; phone keyboard next-word suggestions.

## Teaching sequence
1. **Hook (5 min):** the same word "bank" needs different meanings; a fixed embedding (M05B-L03) cannot do that.
2. **Intuition (20 min):** library analogy; each token asks a question and blends the answers; toy numbers on paper.
3. **Worked example (30 min):** dot-product scores, scaling, stable softmax, weighted sum in numpy; heat map; causal mask; permutation demo showing why position is needed.
4. **Formal detail (15 min):** learned projection matrices W_Q, W_K, W_V; multi-head idea; block diagram (attention, add and norm, feed-forward); next-token prediction loop in words.
5. **Practice and quiz (20 min).**

## Common misconceptions
See the front matter. The overflow and wrong-axis mistakes are shown with small, commented-out "broken" examples so the notebook runs top to bottom.

## Exercise plan
- **Warm-up:** stable softmax (objective 1).
- **Practice:** attention function with optional causal mask (objectives 1, 2).
- **Challenge:** one toy transformer block with fixed, given weights predicting the next word; permutation property with and without positions (objectives 2, 3).
Nothing is trained: all weights are given small arrays, so results are exact and fast.

## Quiz plan
Five questions: two each for objectives 1 and 2, one for objective 3. q1 is predict-output and executed.

## Notebook plan
- numpy and matplotlib only; no torch needed. An optional cell comparing with torch.nn.MultiheadAttention is guarded by RUN_OPTIONAL = False.
- Cells: toy vectors, scores, softmax, attention, heat map, mask, permutation demo, toy block, exercises, quiz, summary.
- About 10 s on CPU.

## Resources and licences
| Resource | Access | Licence | Use |
|---|---|---|---|
| RES-HF-LLM-COURSE-HOW-TRANSFORMERS-WORK -- LLM Course chapter 1, "How do Transformers work?" | free to access | expected Apache-2.0 (unverified) | link |
| RES-NUMPY-MATMUL -- numpy.matmul reference | public documentation | expected BSD-3-Clause (unverified) | link |
| RES-PYTORCH-MULTIHEAD-ATTENTION -- torch.nn.MultiheadAttention API reference | public documentation | expected BSD-3-Clause style (unverified) | link |
Data: hand-made toy vectors only.

## Accessibility and low-bandwidth
See the front matter. The lesson is light: no model files, small heat maps.

## Risks and open questions
1. The toy block omits layer normalisation and multiple heads to stay readable; both are named in the text. Confirm.
2. The toy "next word" is chosen by hand-set weights, which the lesson states plainly so learners do not think the block learned it.

## Owner approval
Pending. Draft for delegated approval by the orchestrator (D-054) after resource verification.
