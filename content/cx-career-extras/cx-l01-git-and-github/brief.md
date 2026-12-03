---
lesson_id: CX-L01
title: "Git and GitHub"
module: CX
brief_status: approved
outcomes: [OUT-CX-01]
objectives:
  - "You will be able to explain Git's model (working directory, staging area, commits, branches) and predict which changes a short sequence of git commands records."
  - "You will be able to write the correct git command sequence for common tasks: clone or init, add, commit with a clear message, create and switch branches, merge, pull and push."
  - "You will be able to use GitHub collaboration ideas (fork, pull request, review, issue) and write a .gitignore that keeps secrets, large data and generated files out of a repository."
prerequisites: [M00-L01, M01-L04]
recommended: []
duration_minutes: 75
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "Keeping a history of a data-analysis notebook so you can go back to the version that worked last Tuesday."
  alternatives:
    - region: india
      description: "Three classmates in different cities working on one college mini-project without e-mailing 'final_v3_really_final.ipynb' around."
    - region: global
      description: "Suggesting a typo fix to a public tutorial through a fork and a pull request."
datasets: []
resources_to_verify: [RES-PROGIT-BOOK, RES-GITHUB-DOCS-HELLO-WORLD, RES-GIT-DOCS-REFERENCE]
misconceptions:
  - "Git and GitHub are the same thing; Git is the version-control tool, GitHub is one website that hosts Git repositories."
  - "A commit is saved on GitHub; it stays local until you push."
  - "git add saves the file; it only stages the current version for the next commit."
  - "Deleting a committed secret in a new commit removes it; it stays in the history and must be revoked."
  - "A branch is a copy of all files; it is a movable label pointing at a commit."
exercise_plan:
  warm-up: "Using the notebook's tiny Git simulator (stdlib), run stage() and commit() calls and predict which files each commit contains. Check: the learner's predicted dict equals the simulator's result."
  practice: "Put shuffled git commands (shown as text, never executed) in the correct order for 'clone, branch, change, commit, push, open PR'. Check: the learner's list equals the reference order."
  challenge: "Write gitignore_lines (a list of patterns) so that .env, data/*.csv, __pycache__/ and *.pyc are ignored but README.md, data/README.md and src/app.py are not. Check: a provided fnmatch-based matcher applied to 10 paths gives the expected ignored set."
quiz_focus:
  - "Git vs GitHub (single-choice) -- objective 1"
  - "After 'git add a.py' and editing a.py again, what will 'git commit' record? (single-choice; staging) -- objective 1"
  - "Which command sends local commits to GitHub? (single-choice) -- objective 2"
  - "Predict the simulator's branch pointer after commit on a new branch (predict-output, executed) -- objective 2"
  - "You committed an API key: what must you do first? (single-choice; revoke the key) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "The working directory / staging / commit diagram has a text description and a printed simulator trace."
  - "Git commands are shown as copyable text, never as screenshots; nothing needs to be installed to complete the exercises."
  - "Standard library only, so the exercises can run in the in-browser runner (D-053)."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: CX-L01 Git and GitHub

## Summary
The learner understands how Git records history and how GitHub supports collaboration, and can write the commands for everyday tasks. A small standard-library simulator (hashes and branch pointers) makes the model visible in a notebook; real `git` commands are shown as text and never executed. Later lessons (M07, CX-L02, CX-L04) build on it.

## Learner profile and prerequisites
- Requires M00-L01 (how programs run, Colab). Basic Python lists and dicts help with the simulator.
- Must not assume: a terminal, a GitHub account or Git installed; installing Git is an optional step.

## Learning objectives
1. Git's model and predicting command effects. Evidence: warm-up; quiz q1, q2.
2. Command sequences for common tasks. Evidence: practice; quiz q3, q4.
3. Collaboration and .gitignore. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** notebook version history.
- **Alternative (India):** a three-person college mini-project.
- **Alternative (global):** a typo fix through a fork and a pull request.

## Teaching sequence
1. **Hook (5 min):** a folder of "final_v3" files; what went wrong?
2. **Model (15 min):** working directory, staging area, commits (content hashes), branches as labels; simulator demo.
3. **Everyday commands (20 min):** init/clone, status, add, commit, log, branch, switch, merge, pull, push, shown as text with expected output described.
4. **GitHub (15 min):** remote, fork, pull request, review, issues, `.gitignore`, secrets.
5. **Exercises and quiz (20 min).**

## Common misconceptions
See the front matter. The simulator demonstrates "add then edit" and "commit is local"; the secrets case is told as a checklist (revoke, then clean).

## Exercise plan
- **Warm-up:** predict simulator commits. **Practice:** order git commands. **Challenge:** write .gitignore patterns.
Checks fail on the `...` starter and pass on the reference solution; no `git` process is run.

## Quiz plan
Two questions each for objectives 1 and 2, one for objective 3. The simulator predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- Standard library only (`hashlib`, `fnmatch`); the simulator is about 40 lines in the notebook.
- Cells: setup, simulator, demo, commands as text (markdown), .gitignore matcher, three exercise pairs, quiz, summary. Runtime under 5 s.

## Resources and licences
- RES-PROGIT-BOOK (proposed in resources/pending/WO-A4.yaml; expected CC BY-NC-SA 3.0, unverified) -- link only.
- RES-GITHUB-DOCS-HELLO-WORLD (proposed; GitHub Docs content expected CC BY 4.0, unverified) -- link.
- RES-GIT-DOCS-REFERENCE (proposed; expected GPL-2.0 documentation, unverified) -- link.

## Accessibility and low-bandwidth
See the front matter. No video; one SVG diagram under 30 KB.

## Risks and open questions
1. The simulator simplifies Git (no trees, no merges with conflicts); the lesson says so.
2. The `.gitignore` matcher uses `fnmatch`, which differs from Git's rules in edge cases; patterns are chosen to behave the same, and the difference is noted.
3. Resources unverified; verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.
