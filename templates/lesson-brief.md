---
# Lesson brief -- filled in by the Project Owner (about 15 minutes) or drafted by an agent for owner approval.
# Machine-checked against schemas/brief.schema.json and curriculum/manifest.yaml.
lesson_id: "{{LESSON_ID}}"            # e.g. M01-L03; must exist in curriculum/manifest.yaml
title: "{{TITLE}}"
module: "{{MODULE_ID}}"
brief_status: draft                   # draft | approved | changes_requested
outcomes: ["{{OUT-ID}}"]              # must equal the manifest entry
objectives:                           # exactly 3, measurable, start with "You will be able to "
  - "You will be able to {{VERB}} ..."
  - "You will be able to {{VERB}} ..."
  - "You will be able to {{VERB}} ..."
prerequisites: []                     # must equal the manifest entry
recommended: []
duration_minutes: 60                  # 45-90, learner time
difficulty: beginner                  # beginner | intermediate | advanced
context_examples:
  primary: {region: global, description: "{{one real-world example that motivates the topic}}"}
  alternatives: [{region: india, description: "{{a second example for another audience}}"}]
datasets: []                          # [{name, source, resource_id, license_status: verified|unverified|synthetic-original}]
resources_to_verify: ["{{RES-ID}}", "{{RES-ID}}"]   # catalogue ids; must be verified before the brief is approved
misconceptions: ["{{...}}", "{{...}}", "{{...}}"]  # 3-6 real beginner mistakes
exercise_plan:
  warm-up: "{{recall/apply one idea}}"
  practice: "{{combine ideas}}"
  challenge: "{{small open problem, still auto-checkable}}"
quiz_focus: ["{{q1}}", "{{q2}}", "{{q3}}", "{{q4}}", "{{q5}}"]
notebook: {cpu_only: true, extra_packages: [], colab_primer: false, estimated_runtime_seconds: 30}
accessibility: ["{{e.g. every diagram has a text description}}"]
approval: {approved_by: null, approved_on: null}   # set by the Project Owner only
---

# Brief: {{LESSON_ID}} {{TITLE}}

## Summary
{{Two or three sentences: what the learner can do after this lesson and why it is next in the sequence.}}

## Learner profile and prerequisites
{{Who arrives here, what they already know (link prerequisite lessons), what must not be assumed.}}

## Learning objectives
{{Restate the three objectives and how each will be evidenced (exercise, quiz question).}}

## Context examples
{{Primary example and alternatives. Global examples are welcome; keep India-context examples where they help (D-010).}}

## Teaching sequence
{{Ordered outline: hook -> intuition (plain words + diagram) -> worked example -> formal detail -> practice.}}

## Common misconceptions
{{3-5 mistakes beginners actually make, each with the fix the lesson will teach.}}

## Exercise plan
{{Warm-up, practice, challenge: task, expected answer shape, and the automatic check idea.}}

## Quiz plan
{{Five questions: which objective each assesses, question type, and the misconception it probes.}}

## Notebook plan
{{Cells, data (small, licensed or synthetic), CPU-only, extra packages pinned, runtime estimate.}}

## Resources and licences
{{2-3 catalogue resources with access + licence status; datasets with licence (D-012).}}

## Accessibility and low-bandwidth
{{Alt text, text equivalents for diagrams, page weight, phone reading vs laptop for coding.}}

## Risks and open questions
{{Anything the owner must decide before drafting.}}

## Owner approval
{{Left blank for the Project Owner: approve, or list changes requested.}}
