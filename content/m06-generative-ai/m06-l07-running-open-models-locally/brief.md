---
lesson_id: M06-L07
title: "Running open models locally"
module: M06
brief_status: approved
outcomes: [OUT-M06-08]
objectives:
  - "You will be able to estimate whether an open-weight model fits a computer's memory from its parameter count and quantisation (bits per weight) with a small calculator."
  - "You will be able to explain the local workflow with Ollama or llama.cpp (get GGUF weights, run the model, call a local HTTP endpoint) and check a model's licence before use."
  - "You will be able to write client code that builds a request for a local model endpoint and falls back with a clear message when no server is running, with real calls guarded by RUN_OPTIONAL = False."
prerequisites: [M06-L01]
recommended: []
duration_minutes: 60
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "A student with an 8 GB laptop wants to summarise their own notes offline, without sending them to a hosted service."
  alternatives:
    - region: india
      description: "A small clinic or school with unreliable internet wants a model that keeps working offline on one shared desktop."
    - region: global
      description: "A researcher must keep interview transcripts on their own machine and needs to know which model sizes fit."
datasets:
  - name: "Table of fictional model sizes (parameters, quantisation, context length)"
    source: "Written for this lesson inside the notebook"
    license_status: synthetic-original
resources_to_verify: [RES-OLLAMA-DOWNLOAD, RES-OLLAMA-LIBRARY, RES-HF-GGUF]
misconceptions:
  - "Running locally makes everything private and safe; you still need to check the download source, the licence and what the software sends out."
  - "Quantisation is free; fewer bits per weight save memory but can lower quality."
  - "A 7-billion-parameter model needs 7 GB; memory depends on bits per weight plus overhead for the context (KV cache) and the runtime."
  - "Open weights allow any use; each model licence has its own conditions."
  - "A GPU is required; small quantised models run on CPU, only more slowly."
exercise_plan:
  warm-up: "Write weights_gb(params_billion, bits_per_weight) returning gigabytes (1e9 bytes). Check: 7B at 4 bits gives 3.5; 8B at 16 bits gives 16.0."
  practice: "Write fits(models, ram_gb, overhead_gb) returning names of models whose weights plus overhead fit. Check: exact list for two machines (8 GB and 16 GB)."
  challenge: "Write build_request(model, prompt, temperature) returning the documented JSON body, and ask_local(prompt, transport) that returns a fallback message when transport raises ConnectionError. Check: exact dict; a fake transport that raises gives the fallback text; a fake that returns a reply gives the reply."
quiz_focus:
  - "Predict weights_gb(13, 4) (predict-output, executed) -- objective 1"
  - "Why can a model that fits on paper still run out of memory with long inputs? (single-choice; KV cache) -- objective 1"
  - "What is GGUF? (single-choice) -- objective 2"
  - "True/false: an open-weight model can be used for any purpose -- objective 2"
  - "What should client code do when the local server is not running? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "Installation steps are given as numbered text for Windows, macOS and Linux, with no screenshots required to follow them."
  - "The memory calculator prints a text table, so no chart is needed."
  - "The lesson is fully useful without installing anything; the install is an optional, clearly marked path (D-034)."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: M06-L07 Running open models locally

## Summary
The learner learns how to run an open-weight model on their own computer for free, and how to decide beforehand whether it will fit. The runnable part is a memory calculator and a local-endpoint client tested with fake transports; real downloads and calls are optional and guarded (D-051). It gives every other M06 lesson a free path to a real model.

## Learner profile and prerequisites
- Requires M06-L01 (parameters, tokens, sampling); comfort installing software is helpful for the optional part.
- Must not assume: a GPU, admin rights, fast internet, or that the learner will install anything.

## Learning objectives
1. Memory estimate from parameters and quantisation. Evidence: warm-up, practice; quiz q1, q2.
2. Local workflow and licence check. Evidence: worked walkthrough; quiz q3, q4.
3. Client with fallback, guarded calls. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** a student summarising notes offline on 8 GB of RAM.
- **Alternative (India):** an offline school or clinic desktop.
- **Alternative (global):** a researcher who must keep transcripts local.

## Teaching sequence
1. **Hook (5 min):** "Can my laptop run a language model?" Do the arithmetic first.
2. **Memory maths (15 min):** parameters x bits / 8, plus overhead; quantisation trade-off.
3. **Local workflow (15 min):** Ollama and llama.cpp as examples ("examples at the time of writing (2026); check current options"): install, pull a GGUF model, run, local HTTP endpoint; read the licence and model card first. Shown as text; nothing runs in CI.
4. **Client code (10 min):** build the request, inject a transport, handle "server not running"; optional real call guarded by `RUN_OPTIONAL = False`.
5. **Exercises and quiz (15 min).**

## Common misconceptions
See the front matter. The calculator shows the "7B = 7 GB" error directly; the licence point uses a fictional licence excerpt.

## Exercise plan
- **Warm-up:** weights in GB. **Practice:** which models fit. **Challenge:** request builder and fallback with a fake transport.
Checks never touch the network; they fail on the `...` starter and pass on the reference solution.

## Quiz plan
Two questions each for objectives 1 and 2, one for objective 3. The weights_gb question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- Standard library only (`json`, `urllib.request` only inside the optional cell).
- Cells: setup, calculator, fits table, workflow (markdown, commands as text), client with fake transport, optional guarded real call, three exercise pairs, quiz, summary.
- The optional cell is `RUN_OPTIONAL = False` and must never run in CI. Runtime under 5 s.

## Resources and licences
- RES-OLLAMA-DOWNLOAD and RES-OLLAMA-LIBRARY (proposed in resources/pending/WO-A4.yaml; website licence unknown, link only, unverified).
- RES-HF-GGUF (proposed; expected Apache-2.0, unverified) -- link; it also points to llama.cpp.
Data: fictional size table, synthetic-original.

## Accessibility and low-bandwidth
See the front matter. Learners are warned that model downloads are several GB, so they can choose a small model or skip the optional part.

## Risks and open questions
1. The request format of local servers can change; the lesson shows it as an example "examples at the time of writing (2026); check current options" and the check uses our own documented shape.
2. llama.cpp's home is on GitHub, outside this work order's host list; it is named in text and reached through RES-HF-GGUF. Owner to decide on a direct link.
3. Resources unverified; Ollama site licence is likely proprietary, so link only.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
