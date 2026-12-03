---
lesson_id: CX-L04
title: "Contributing to open source"
module: CX
brief_status: approved
outcomes: [OUT-CX-04]
objectives:
  - "You will be able to choose a suitable first contribution (documentation fix, labelled beginner issue, reproducible bug report) after reading a project's CONTRIBUTING file, code of conduct and licence."
  - "You will be able to write a minimal reproducible bug report and a pull request description with summary, motivation, changes and how it was tested."
  - "You will be able to fix a small bug in someone else's function and add a test that fails before the fix and passes after it, following the existing style."
prerequisites: [CX-L01, M01-L08]
recommended: []
duration_minutes: 60
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "Fixing an off-by-one error in a small open-source utility's moving-average function and adding a test."
  alternatives:
    - region: india
      description: "Improving the documentation of a regional-language text tool by adding a usage example for Hindi input."
    - region: global
      description: "Reporting a confusing error message in a data library with a five-line reproduction."
datasets: []
resources_to_verify: [RES-GITHUB-DOCS-CONTRIBUTING-TO-A-PROJECT, RES-SKLEARN-CONTRIBUTING, RES-GITHUB-DOCS-LICENSING]
misconceptions:
  - "You must be an expert to contribute; documentation, tests and bug reports are valuable first contributions."
  - "Start with a big feature; small, focused changes are far more likely to be accepted."
  - "Open a pull request straight away; read CONTRIBUTING and ask on the issue first."
  - "A bug report saying 'it does not work' is enough; maintainers need steps, expected vs actual result and versions."
  - "Maintainers owe a quick review; most are volunteers, so be patient and polite."
exercise_plan:
  warm-up: "Given 6 fictional issues (title, labels, size, last activity), write pick_first_issues(issues) returning ids that are labelled for beginners, small and active. Check: exact id list."
  practice: "Write a bug report string for the provided buggy moving_average and pass check_report(text): has 'Steps to reproduce', 'Expected', 'Actual', 'Version' sections and a code block. Check: check_report returns []."
  challenge: "Fix moving_average and write test_moving_average_edge(). Check: the learner's test fails on the original buggy function and passes on the fixed one (both run by the check cell), and the fixed function passes hidden reference cases."
quiz_focus:
  - "Which is the best first contribution for a new contributor? (single-choice) -- objective 1"
  - "Where do you find a project's rules for contributions? (single-choice) -- objective 1"
  - "What is missing from a given bug report? (single-choice) -- objective 2"
  - "Predict moving_average([1,2,3,4], 2) for the fixed function (predict-output, executed) -- objective 3"
  - "Why should a new test fail before the fix? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 3
accessibility:
  - "The contribution workflow (fork, branch, commit, push, pull request, review) is a numbered text list with a text-described diagram."
  - "Standard library only, so the exercises can run in the in-browser runner (D-053)."
  - "Communication advice covers clear, polite English for non-native speakers, with example phrases."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: CX-L04 Contributing to open source

## Summary
The learner learns how to make a first useful contribution to an open-source project: choose a fitting task, report a bug well, and submit a small fix with a test. The fix-and-test cycle is simulated in the notebook on a toy function, so no account or real repository is needed. It applies CX-L01 (Git) and M01-L08 (reading others' code).

## Learner profile and prerequisites
- Requires CX-L01 (Git and GitHub) and M01-L08 (modules and reading others' code).
- Must not assume: a GitHub account, prior contributions or confidence in English.

## Learning objectives
1. Choose a first contribution after reading project rules. Evidence: warm-up; quiz q1, q2.
2. Bug report and PR description. Evidence: practice; quiz q3.
3. Fix with a failing-then-passing test. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (global):** an off-by-one fix in a utility.
- **Alternative (India):** a documentation example for Hindi input in a text tool.
- **Alternative (global):** a minimal reproduction of a confusing error message.

## Teaching sequence
1. **Hook (5 min):** most of the tools in this course are open source; who maintains them?
2. **Finding a task (10 min):** CONTRIBUTING, code of conduct, licence, beginner labels, asking first.
3. **Reporting (10 min):** minimal reproducible example; PR description template.
4. **Fixing (15 min):** read the function, write a failing test, fix, run tests; the workflow on GitHub shown as text.
5. **Exercises and quiz (20 min).**

## Common misconceptions
See the front matter. Real project contribution guides (e.g. scikit-learn's) are linked as examples of the rules learners will meet.

## Exercise plan
- **Warm-up:** pick suitable issues. **Practice:** structured bug report. **Challenge:** fix plus a test that discriminates buggy from fixed.
Checks fail on the `...` starter and pass on the reference solution.

## Quiz plan
Two questions for objective 1, one for objective 2, two for objective 3. The moving_average question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- Standard library only; the toy function, its bug and the issues are written in the notebook.
- Cells: setup, issues table, buggy function, report template, test-first fix, three exercise pairs, quiz, summary. Runtime under 3 s.

## Resources and licences
- RES-GITHUB-DOCS-CONTRIBUTING-TO-A-PROJECT and RES-GITHUB-DOCS-LICENSING (proposed in resources/pending/WO-A4.yaml; GitHub Docs content expected CC BY 4.0, unverified) -- link.
- RES-SKLEARN-CONTRIBUTING (proposed; expected BSD-3-Clause, unverified) -- link as a real-world example.

## Accessibility and low-bandwidth
See the front matter. Text only; no video.

## Risks and open questions
1. Learners may open low-quality PRs on real projects; the lesson stresses asking first and respecting maintainers' time.
2. No real contribution is required to pass; a real one is suggested as optional.
3. Resources unverified; verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
