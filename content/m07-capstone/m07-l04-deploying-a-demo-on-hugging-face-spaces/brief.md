---
lesson_id: M07-L04
title: "Deploying a demo on Hugging Face Spaces"
module: M07
brief_status: approved
outcomes: [OUT-M07-04]
objectives:
  - "You will be able to package a trained model for a demo: save and reload it, list pinned requirements, and write a predict function with input validation that you test locally."
  - "You will be able to run your demo locally as the main path, and describe the files of a hosted demo (app.py, requirements.txt, README metadata) and the options for sharing it, without relying on a paid plan."
  - "You will be able to run an automated pre-deployment check for secrets, licence, model card, example inputs and clear error messages on your project files."
prerequisites: [M07-L03, CX-L01]
recommended: []
duration_minutes: 75
difficulty: intermediate
context_examples:
  primary:
    region: global
    description: "A small web demo where a shop owner enters order details and sees the predicted chance of a late delivery."
  alternatives:
    - region: india
      description: "A demo for the synthetic crop-yield model that a cooperative officer can try on a phone browser."
    - region: global
      description: "A private Space, or a local-only app on the learner's own laptop, for a learner who does not want a public demo."
datasets:
  - name: "Late-delivery orders (synthetic, seeded; small sample)"
    source: "Generated in the notebook with numpy, fixed seed"
    license_status: synthetic-original
resources_to_verify: [RES-HF-SPACES-OVERVIEW, RES-HF-SPACES-GRADIO, RES-SKLEARN-MODEL-PERSISTENCE]
misconceptions:
  - "Putting an access token in app.py is fine because the repository is mine; Spaces repositories can be public and tokens belong in secrets settings."
  - "'It works on my machine' means it works on the Space; unpinned package versions often break the build."
  - "A demo must be public; a private Space or a local-only run also meets the goal (D-006)."
  - "Loading any pickle file is safe; unpickling can run code, so only load files you created."
  - "Hosting is free and unlimited forever; plans and hardware change, so check the current pricing page instead of trusting a lesson."
exercise_plan:
  warm-up: "Save the trained pipeline with pickle to a temporary folder, reload it and compare. Check: identical predictions on 20 rows; the file exists and is under a size limit."
  practice: "Write predict(order) that validates types and ranges and returns either {'late_probability': p} or {'error': message}. Check: a valid input gives a probability in [0, 1] equal to the model's; three invalid inputs give specific error messages."
  challenge: "Write preflight(files) for a dict {path: content} that reports: token-like strings (e.g. 'hf_' followed by many characters), unpinned lines in requirements.txt, missing README metadata keys (sdk, app_file), missing LICENSE or model card. Check: exact report for a flawed and a clean project."
quiz_focus:
  - "Why reload the model and compare predictions before deploying? (single-choice) -- objective 1"
  - "Predict predict({'distance_km': -5}) output type (predict-output, executed; validation) -- objective 1"
  - "Which file tells a Space which SDK and entry file to use? (single-choice) -- objective 2"
  - "True/false: the demo must be public to complete the capstone -- objective 2"
  - "Where should an access token go instead of app.py? (single-choice) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, scikit-learn]
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
  - "Deployment steps are numbered text with the exact field names, so they can be followed with a screen reader and without screenshots."
  - "The demo template uses labelled inputs and text output; learners are asked to check it with keyboard only."
  - "Everything except the final upload works offline; the upload is optional (D-006, D-034)."
approval: {approved_by: "project-owner (delegated decision D-038, D-054)", approved_on: "2026-11-20"}
---

# Brief: M07-L04 Deploying a demo on Hugging Face Spaces

## Summary
The learner packages the capstone model, tests it locally, and learns how to publish it as a small web demo on Hugging Face Spaces with a free account. A private Space or a local-only app is offered as an equal alternative (D-006). An automated preflight check prevents the most common mistakes, especially leaked tokens.

## Learner profile and prerequisites
- Requires M07-L03 (README, model card, clean repository) and CX-L01 (Git).
- Must not assume: a Hugging Face account, a credit card, a public profile, or web development skills.

## Learning objectives
1. Package and test the model locally. Evidence: warm-up, practice; quiz q1, q2.
2. Local demo as the main path; hosted-demo files and sharing options without relying on a paid plan (D-065). Evidence: walkthrough; quiz q3, q4.
3. Pre-deployment check. Evidence: challenge; quiz q5.

## Context examples
- **Primary (global):** late-delivery demo for a shop owner.
- **Alternative (India):** a phone-friendly crop-yield demo (synthetic model).
- **Alternative (global):** private Space or local-only app.

## Teaching sequence
1. **Hook (5 min):** a model in a notebook helps nobody else; a link they can click does.
2. **Packaging (20 min):** save, reload, compare; predict function with validation; pinned requirements.
3. **Spaces (15 min):** app.py, requirements.txt, README metadata; Gradio app shown as text (Gradio and Streamlit are examples, "examples at the time of writing (2026); check current options"); creating a Space, private visibility, secrets settings; no hardware or quota claims.
4. **Preflight (10 min):** secrets, licence, model card, examples, errors.
5. **Exercises and quiz (25 min).**

## Common misconceptions
See the front matter. The preflight check is run on a flawed project containing a fake, clearly invalid token string.

## Exercise plan
- **Warm-up:** save/reload with identical predictions. **Practice:** validated predict function. **Challenge:** preflight checker.
Checks use temporary files and strings only; they fail on the `...` starter and pass on the reference solution.

## Quiz plan
Two questions each for objectives 1 and 2, one for objective 3. The predict-output question is executed by the validator. Answers in `<details>` blocks.

## Notebook plan
- numpy and scikit-learn; Gradio is not installed. The app file is written as a string; launching it is an optional cell guarded by `RUN_OPTIONAL = False`.
- Cells: setup, train small model, save/reload, predict, app.py and requirements as text, preflight, three exercise pairs, quiz, summary. Runtime about 15 s.

## Resources and licences
- RES-HF-SPACES-OVERVIEW and RES-HF-SPACES-GRADIO (proposed in resources/pending/WO-A4.yaml; expected Apache-2.0, unverified) -- link.
- RES-SKLEARN-MODEL-PERSISTENCE (proposed; expected BSD-3-Clause, unverified) -- link, including its security warning about pickle.
Data: synthetic-original.

## Accessibility and low-bandwidth
See the front matter. The lesson page itself has no embedded demo, so it stays light.

## Risks and open questions
1. Space metadata keys and the creation UI can change; the lesson cites the docs "examples at the time of writing (2026); check current options" and a reviewer must re-check before release.
2. The fake token string must not match any real token format scanner in a way that blocks our own repository; use an obviously fake value.
3. Resources unverified; verify before approval.

## Owner approval
Pending. Drafted by WO-A4 (Curriculum Researcher) for the orchestrator's delegated approval.

**Amendment 2026-11-30 (orchestrator, D-061):** the Hugging Face Spaces overview page (checked 2026-11-30 by the author agent) states that Gradio/Docker Spaces need a paid plan while static Spaces are free. No paid service may be required (D-038/MASTER_PROMPT), so the primary path is running the demo locally; free static hosting is optional; the lesson states no prices and tells learners to check current plans.
