---
lesson_id: M07-L03
title: "Documentation, GitHub portfolio and presenting results"
module: M07
brief_status: approved
outcomes: [OUT-M07-03, OUT-M07-05, OUT-M07-06]
objectives:
  - "You will be able to write a project README and a model card with the required sections (problem, data and licence, method, results with spread, limitations, how to run) and check them automatically."
  - "You will be able to organise a portfolio repository (folder layout, pinned requirements, licence, reproducible notebook, no secrets or private data) and decide what to publish, including a private option."
  - "You will be able to present results to a non-technical audience in a short five-part structure with one key number, honest claims and a clear next step."
prerequisites: [M07-L02, CX-L01, CX-L02]
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "Documenting the late-delivery capstone so a shop owner, a reviewer and a future employer can each find what they need."
  alternatives:
    - region: india
      description: "Presenting the synthetic crop-yield model to a farmer cooperative meeting in three minutes, in plain language."
    - region: global
      description: "Preparing a capstone for a portfolio that stays private and is shared only by invitation."
datasets:
  - name: "Results dict and repository file list from the M07 example project"
    source: "Written for this lesson inside the notebook"
    license_status: synthetic-original
resources_to_verify: [RES-HF-MODEL-CARDS, RES-GITHUB-DOCS-ABOUT-READMES, RES-GITHUB-DOCS-PROFILE-README]
misconceptions:
  - "A README is notes for yourself; it is written for a stranger who must run and judge the project."
  - "Publish everything; data files, API tokens and personal data must stay out of the repository."
  - "A portfolio must be public; publication is optional and private sharing is a valid choice (D-006)."
  - "Hiding limitations makes the project look stronger; reviewers trust projects that state them."
  - "More charts make a better talk; one clear chart and one key number work better."
exercise_plan:
  warm-up: "Write missing_sections(markdown, required) using '## ' headings, and apply it to a README and a model card. Check: exact missing lists for two weak documents, [] for the complete ones."
  practice: "Write check_repo(paths) that reports missing README.md, LICENSE, requirements.txt or notebooks/ and forbidden files (.env, *.pem, data/raw/*). Check: exact report dict for two file lists."
  challenge: "Write results_table(results) producing a Markdown table sorted by mean with 'mean +/- std' cells, and overclaims(text) that flags words such as 'proves', 'always', '100%' and 'guaranteed'. Check: exact table string; flagged words for a sample summary."
quiz_focus:
  - "Which section tells a stranger how to reproduce the results? (single-choice) -- objective 1"
  - "Predict missing_sections output for a short README string (predict-output, executed) -- objective 1"
  - "Which file must never be committed? (single-choice) -- objective 2"
  - "True/false: a portfolio project has to be public to count -- objective 2"
  - "Pick the most honest one-sentence result for a non-technical audience (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "README and model-card templates are plain Markdown; slide guidance is text, with a reminder to add alt text to every chart."
  - "Standard library only, so the exercises can run in the in-browser runner (D-053)."
  - "Presentation advice includes speaking slowly, captions for recorded talks and readable font sizes."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: M07-L03 Documentation, GitHub portfolio and presenting results

## Summary
The learner turns the capstone into something other people can read, run and trust: a README, a model card, a clean repository and a short talk. Automatic checks catch missing sections, forbidden files and overclaiming. Publication stays optional, with a private path (D-006).

## Learner profile and prerequisites
- Requires M07-L02 (results to report), CX-L01 (Git and GitHub) and CX-L02 (README writing).
- Must not assume: a public GitHub profile, design skills or confidence in public speaking.

## Learning objectives
1. README and model card with required sections. Evidence: warm-up; quiz q1, q2.
2. Portfolio repository and publication choice. Evidence: practice; quiz q3, q4.
3. Honest presentation. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** documenting the late-delivery project for three audiences.
- **Alternative (India):** a three-minute talk to a farmer cooperative.
- **Alternative (global):** a private, invite-only portfolio.

## Teaching sequence
1. **Hook (5 min):** two repositories with the same model; which one would a reviewer open?
2. **README and model card (20 min):** required sections, uncertainty, licence of code and data; model cards as a standard format.
3. **Portfolio repository (15 min):** layout, requirements, licence, `.gitignore`, pinned seeds; public vs private choice.
4. **Presenting (15 min):** problem, data, approach, result, limitation and next step; one chart with alt text.
5. **Exercises and quiz (20 min).**

## Common misconceptions
See the front matter. The worked example rewrites an overclaiming summary into an honest one.

## Exercise plan
- **Warm-up:** section checker. **Practice:** repository checker. **Challenge:** results table and overclaim flagger.
Checks compare exact strings and dicts; they fail on the `...` starter and pass on the reference solution.

## Quiz plan
Two questions each for objectives 1 and 2, one for objective 3. The predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- Standard library only; all inputs are strings and lists in the notebook.
- Cells: setup, templates, section checker, repository checker, results table, presentation outline, three exercise pairs, quiz, summary. Runtime under 5 s.

## Resources and licences
- RES-HF-MODEL-CARDS (proposed in resources/pending/WO-A4.yaml; expected Apache-2.0, unverified) -- link.
- RES-GITHUB-DOCS-ABOUT-READMES and RES-GITHUB-DOCS-PROFILE-README (proposed; GitHub Docs content expected CC BY 4.0, unverified) -- link.
Data: original strings, synthetic-original.

## Accessibility and low-bandwidth
See the front matter. No video is required; a recorded talk is optional.

## Risks and open questions
1. Three outcomes in 75 minutes is dense; the presentation part may need its own project task (PRJ-M07).
2. Keyword-based overclaim detection is crude; the lesson presents it as a prompt for human review.
3. Resources unverified; verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
