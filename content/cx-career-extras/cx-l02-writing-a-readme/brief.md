---
lesson_id: CX-L02
title: "Writing a README"
module: CX
brief_status: approved
outcomes: [OUT-CX-02]
objectives:
  - "You will be able to list the sections a good project README needs (title and one-line purpose, how to install and run, example, data and licence, results or status, contact or contributing) and say who each section serves."
  - "You will be able to write a README in Markdown with headings, a fenced code block with the run command, a link and a licence line."
  - "You will be able to check a README string automatically for required sections, empty sections and placeholder text, and improve a weak README until it passes."
prerequisites: [CX-L01, M01-L06]
recommended: []
duration_minutes: 45
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "A README for a small weather-data analysis project that a stranger should be able to run in five minutes."
  alternatives:
    - region: india
      description: "A README for a cricket-statistics notebook shared with a college coding club."
    - region: global
      description: "Improving the one-line README of an open-source helper script before asking others to use it."
datasets: []
resources_to_verify: [RES-GITHUB-DOCS-ABOUT-READMES, RES-GITHUB-DOCS-BASIC-WRITING, RES-GITHUB-DOCS-LICENSING]
misconceptions:
  - "A README should explain everything; it should get a stranger started quickly and link to details."
  - "Install and run steps are obvious; missing steps are the most common reason people give up."
  - "No licence means anyone may reuse the code; without a licence the default is that others have no permission."
  - "Screenshots of code are fine; code must be text so it can be copied and read by screen readers."
  - "Jargon makes a README look professional; plain words reach more readers."
exercise_plan:
  warm-up: "Write headings(markdown) returning the '## ' headings in order. Check: exact list for two README strings."
  practice: "Write readme_report(markdown, required) returning missing sections, empty sections and lines containing 'TODO' or 'lorem'. Check: exact report dict for a weak README."
  challenge: "Rewrite the weak README string (as weather_readme) so readme_report returns no problems, it contains a fenced code block with 'python' and a 'License' section that names a licence. Check: empty report and the two content conditions."
quiz_focus:
  - "Which section helps a stranger run the project? (single-choice) -- objective 1"
  - "True/false: code without a licence may be reused freely -- objective 1"
  - "Which Markdown makes a level-2 heading? (single-choice) -- objective 2"
  - "Predict headings('# A\\n## B\\ntext\\n## C') (predict-output, executed) -- objective 3"
  - "Which README line would the checker flag? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 3
accessibility:
  - "Guidance includes accessible README practice: descriptive link text, alt text for images, heading order, no text in images."
  - "Standard library only, so the exercises can run in the in-browser runner (D-053)."
  - "Short lesson suitable for reading on a phone; exercises are plain text editing."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: CX-L02 Writing a README

## Summary
The learner writes a README that lets a stranger understand, run and reuse a project, and checks it with a small script. This is a short lesson that every later project and the capstone documentation (M07-L03) rely on.

## Learner profile and prerequisites
- Requires CX-L01 (what a repository is). Basic Python strings and lists for the checker.
- Must not assume: a GitHub account or prior Markdown knowledge.

## Learning objectives
1. Required sections and their readers. Evidence: worked example; quiz q1, q2.
2. Markdown README with code block, link and licence. Evidence: challenge; quiz q3.
3. Automatic checking and improvement. Evidence: warm-up, practice, challenge; quiz q4, q5.

## Context examples
- **Primary (global):** a weather-data project README.
- **Alternative (India):** a cricket-statistics notebook for a coding club.
- **Alternative (global):** improving an open-source helper's README.

## Teaching sequence
1. **Hook (3 min):** two READMEs for the same project; which one would you try?
2. **Sections (10 min):** purpose, install/run, example, data and licence, status, contributing; who reads each.
3. **Markdown basics (10 min):** headings, lists, links, fenced code, accessible images.
4. **Checker and rewrite (12 min):** build the checker, then improve a weak README.
5. **Exercises and quiz (10 min).**

## Common misconceptions
See the front matter. The licence point links to GitHub's licensing page; the lesson does not give legal advice.

## Exercise plan
- **Warm-up:** heading extractor. **Practice:** README report. **Challenge:** rewrite a weak README until the report is empty.
Checks fail on the `...` starter and pass on the reference solution.

## Quiz plan
Two questions for objective 1, one for objective 2, two for objective 3. The headings predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- Standard library only (`re`); README texts are strings in the notebook.
- Cells: setup, good and weak examples, heading extractor, report, rewrite, three exercise pairs, quiz, summary. Runtime under 3 s.

## Resources and licences
- RES-GITHUB-DOCS-ABOUT-READMES, RES-GITHUB-DOCS-BASIC-WRITING, RES-GITHUB-DOCS-LICENSING (proposed in resources/pending/WO-A4.yaml; GitHub Docs content expected CC BY 4.0, unverified) -- link.

## Accessibility and low-bandwidth
See the front matter. Text only; no images needed.

## Risks and open questions
1. 45 minutes is tight if learners write a README for their own project; that is suggested as homework, not checked.
2. Required-section names vary between communities; the checker accepts a few synonyms (e.g. "Usage" or "How to run").
3. Resources unverified; verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
