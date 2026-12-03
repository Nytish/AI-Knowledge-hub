---
lesson_id: CX-L03
title: "Interview preparation"
module: CX
brief_status: approved
outcomes: [OUT-CX-03]
objectives:
  - "You will be able to answer core machine-learning concept questions (overfitting, bias-variance, train/validation/test, precision vs recall, data leakage) correctly in two or three sentences, checked by auto-graded practice items."
  - "You will be able to solve a short timed coding task (e.g. computing precision and recall from two lists, or a SQL-style group-and-count in Python) with your own tests, explaining your steps aloud."
  - "You will be able to tell a project story with the STAR pattern (situation, task, action, result) in about 60 seconds, with a measurable result and an honest limitation."
prerequisites: [M05-L01, M02-L06]
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "Preparing for a junior data or ML role interview with a concept round, a short coding task and a project discussion."
  alternatives:
    - region: india
      description: "Preparing for a campus placement round where a written aptitude-style concept test comes before the technical interview."
    - region: global
      description: "Preparing to talk about a capstone project at a meetup or in an internship application."
datasets:
  - name: "Practice questions, label lists and sample STAR answers"
    source: "Written for this lesson inside the notebook"
    license_status: synthetic-original
resources_to_verify: [RES-SKLEARN-MODEL-EVAL, RES-PYDOCS-TUTORIAL-DATASTRUCTURES]
misconceptions:
  - "Memorising definitions is enough; interviewers ask why and when, so answers need an example."
  - "Coding silently looks more competent; explaining steps and testing small cases is what is assessed."
  - "Claiming team work as your own work; say 'I' only for what you did."
  - "Hiding limitations; naming one and what you would do next shows judgement."
  - "Precision and recall are interchangeable; each answers a different question about errors."
exercise_plan:
  warm-up: "Answer 8 concept questions by setting answers = {q_id: option}. Check: each answer compared with the key, with a hint naming the concept for every wrong one."
  practice: "Write precision_recall(y_true, y_pred, positive) without scikit-learn, plus two asserts of your own. Check: values equal sklearn-free reference values for three cases, including no predicted positives (precision 0.0 by convention stated in the task)."
  challenge: "Fill star = {situation, task, action, result, limitation} for your capstone or the provided example and pass check_star(star): each part non-empty, total 80-160 words, result contains a number, limitation present, 'I' used in action. Check: check_star returns []."
quiz_focus:
  - "Training accuracy 99%, validation 70%: what is happening? (single-choice; overfitting) -- objective 1"
  - "Which metric matters most when missing a fraud case is costly? (single-choice; recall) -- objective 1"
  - "Predict precision_recall([1,0,1,1],[1,1,0,1],1) (predict-output, executed) -- objective 2"
  - "What should you do first when given a coding task? (single-choice; clarify and test small cases) -- objective 2"
  - "Which STAR result is strongest? (single-choice; measurable and honest) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 3
accessibility:
  - "All practice questions are text; answers are given in <details> blocks for read-only learners."
  - "Standard library only, so the exercises can run in the in-browser runner (D-053)."
  - "Advice includes asking for accommodations, such as extra time or a written format, which candidates are entitled to request."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: CX-L03 Interview preparation

## Summary
The learner practises the three parts of a typical junior data/ML interview: concept questions, a short coding task and a project story. Practice items are auto-checked, so learners get immediate feedback without a partner. Hiring processes vary; the lesson teaches transferable habits, not company-specific tricks.

## Learner profile and prerequisites
- Requires M05-L01 (bias-variance and cross-validation) and M02-L06 (SQL basics with SQLite).
- Must not assume: an existing job offer, a particular country's hiring process, or native English.

## Learning objectives
1. Concept answers. Evidence: warm-up; quiz q1, q2.
2. Timed coding with tests. Evidence: practice; quiz q3, q4.
3. STAR project story. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** a junior data/ML interview.
- **Alternative (India):** a campus placement process with a written concept test.
- **Alternative (global):** talking about a capstone at a meetup or application.

## Teaching sequence
1. **Hook (5 min):** what an interviewer is trying to learn in each round.
2. **Concept round (20 min):** worked answers with "definition, example, when it matters"; auto-checked practice.
3. **Coding round (20 min):** clarify, write tests, code, explain; a worked 10-minute task.
4. **Project round (15 min):** STAR, numbers, honest limitations, questions to ask the interviewer.
5. **Exercises and quiz (15 min).**

## Common misconceptions
See the front matter. The worked STAR example is shown in a weak and a strong version.

## Exercise plan
- **Warm-up:** 8 auto-checked concept items. **Practice:** precision/recall with own tests. **Challenge:** STAR checker.
Checks fail on the `...` starter and pass on the reference solution.

## Quiz plan
Two questions each for objectives 1 and 2, one for objective 3. The precision/recall predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- Standard library only; all items are written in the notebook.
- Cells: setup, concept items, coding task, STAR template, three exercise pairs, quiz, summary. Runtime under 3 s.

## Resources and licences
- RES-SKLEARN-MODEL-EVAL (proposed in resources/pending/WO-A4.yaml; expected BSD-3-Clause, unverified) -- link.
- RES-STATQUEST (catalogue; status unverified, licence unknown) -- link only, for concept refreshers.
- RES-PYDOCS-TUTORIAL-DATASTRUCTURES (proposed; PSF-2.0 expected, unverified) -- link for coding-round basics.

## Accessibility and low-bandwidth
See the front matter. Text only; no video required.

## Risks and open questions
1. Interview practices differ by country and company; the lesson must avoid claims about specific employers or salaries.
2. The STAR word-count check is a guide, not a rule; the lesson says so.
3. RES-STATQUEST is unverified in the catalogue (licence unknown); the new resources are unverified too. Verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
