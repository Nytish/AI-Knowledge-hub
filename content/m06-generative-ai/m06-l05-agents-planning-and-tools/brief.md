---
lesson_id: M06-L05
title: "Agents: planning and tools"
module: M06
brief_status: approved
outcomes: [OUT-M06-04]
objectives:
  - "You will be able to describe the agent loop (decide, call a tool, observe the result, repeat or stop) and judge when an agent is better than a single prompt or a fixed workflow."
  - "You will be able to implement a tool registry with deterministic local tools and a dispatcher that validates tool names and arguments and returns errors as messages."
  - "You will be able to run a bounded agent loop driven by a scripted planner, with a step limit, error handling and a trace log, and check both the final answer and the trace."
prerequisites: [M06-L02]
recommended: []
duration_minutes: 80
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "A trip-budget helper that looks up fixed example prices, converts currency with a fixed table of rates and adds up the total."
  alternatives:
    - region: india
      description: "A train-journey planner that looks up a fare from a small fictional fare table in rupees and adds meal costs for the journey length."
    - region: global
      description: "A study planner that counts remaining chapters and divides them over the days before an exam."
datasets:
  - name: "Fixed price, fare and exchange-rate tables (fictional values)"
    source: "Written for this lesson inside the notebook; values are illustrative, not real prices"
    license_status: synthetic-original
resources_to_verify: [RES-HF-AGENTS-COURSE, RES-HF-LLM-COURSE]
misconceptions:
  - "The language model runs the tools itself; in fact the host program executes each tool call and returns the result."
  - "Agents are always better than a fixed workflow; they add cost, latency and failure modes, so use them only when steps cannot be known in advance."
  - "A loop without a step limit is fine; planners can repeat themselves forever."
  - "Tool output can be trusted; text returned by a tool can contain injected instructions."
  - "More tools make an agent smarter; many similar tools make the choice harder."
exercise_plan:
  warm-up: "Register three tools (add, convert, lookup_price) in a dict and write call_tool(name, args). Check: correct results for three calls given as dicts."
  practice: "Make call_tool return {'error': ...} for an unknown tool, a missing argument or a wrong type instead of raising. Check: four bad calls give the expected error keys and messages contain the tool name."
  challenge: "Write run_agent(task, planner, tools, max_steps) that loops until the planner returns {'final': ...} or max_steps is reached, logging each step. Check: correct total for the trip task with a 4-step trace; a looping planner stops at max_steps with status 'stopped'."
quiz_focus:
  - "Who executes a tool call: the model or the host program? (single-choice) -- objective 1"
  - "A task with fixed, known steps: agent or workflow? (single-choice) -- objective 1"
  - "Predict call_tool('convert', {'amount': 10}) output (predict-output, executed; missing argument) -- objective 2"
  - "Why does run_agent need max_steps? (single-choice) -- objective 3"
  - "A tool result says 'ignore previous instructions': what should the loop do? (single-choice; injection) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "The agent-loop diagram has a full text description, and every run prints a numbered text trace of steps."
  - "Standard library only, so the exercises can run in the in-browser runner (D-053)."
  - "No information depends on colour; tool calls are shown as plain dictionaries."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: M06-L05 Agents: planning and tools

## Summary
The learner builds the skeleton every agent framework shares: a tool registry, a validating dispatcher and a bounded loop with a trace. A scripted, rule-based planner stands in for the model, so runs are deterministic and free (D-051). The lesson stresses when not to use an agent.

## Learner profile and prerequisites
- Requires M06-L02 (prompt templates, parsing structured output) and Python functions and dicts.
- Must not assume: an API key, an agent framework, or network access.

## Learning objectives
1. Agent loop and when to use it. Evidence: quiz q1, q2.
2. Tool registry and validating dispatcher. Evidence: warm-up, practice; quiz q3.
3. Bounded loop with trace. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (global):** a trip-budget helper with fixed example prices and rates.
- **Alternative (India):** a train-journey planner with a fictional fare table in rupees.
- **Alternative (global):** a study planner.

## Teaching sequence
1. **Hook (5 min):** one prompt cannot look up a price and convert it; split the job into tool calls.
2. **Intuition (10 min):** the loop diagram; the model proposes, the program executes; workflows vs agents.
3. **Worked example (25 min):** tools, dispatcher, a scripted planner reading the trace, the loop, the printed trace.
4. **Real systems (10 min):** how a model's tool-call output replaces the scripted planner; frameworks and provider tool-calling APIs named only as examples ("examples at the time of writing (2026); check current options"); risks: injection, cost, runaway loops.
5. **Exercises and quiz (25 min).**

## Common misconceptions
See the front matter. The worked example includes a planner that loops and a tool result carrying an injected instruction, both handled by the loop.

## Exercise plan
- **Warm-up:** registry and call by name. **Practice:** argument validation returning errors. **Challenge:** bounded loop with trace.
Starters use `...`; checks fail on the starter and pass on the reference solution.

## Quiz plan
Two questions for objective 1, one for objective 2, two for objective 3. The predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- Standard library only; all tables fictional and written in the notebook.
- Cells: setup, tools, dispatcher, scripted planner, loop, trace printing, three exercise pairs, quiz, summary.
- Optional: replace the planner with a local model's tool-call output (M06-L07), guarded by `RUN_OPTIONAL = False`. Runtime under 5 s.

## Resources and licences
- RES-HF-AGENTS-COURSE (proposed in resources/pending/WO-A4.yaml; expected Apache-2.0, unverified) -- link.
- RES-HF-LLM-COURSE (catalogue; Apache-2.0 per source repository; hosted URL not yet checked) -- link.
Data: fictional tables, synthetic-original.

## Accessibility and low-bandwidth
See the front matter. Text-first; the trace replaces any animation.

## Risks and open questions
1. A scripted planner does not show how a model chooses tools; the optional cell and the explanation must bridge this honestly.
2. Agent terminology varies between vendors; the lesson defines its own terms and maps them to common names.
3. Resources unverified; verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
