# Architecture (Milestone 0 proposal; deliverables G and I)

Status: Phase 0 design, awaiting owner acceptance (D-027); Milestone 1 implemented the content engine described in sections 2-6. Governing decisions: ADR-0001 (repo canonical, content engine first), ADR-0002 (site framework, undecided).

## 1. Principle
The learning materials and the ability to maintain them are the asset; the website is a *rendering* of them. So: **a framework-neutral content engine first, validated on one pilot lesson, then the site.**

```
 curriculum manifest (YAML) --+
 lesson briefs  (YAML+MD) ----+--> lessons (MD+front matter) + notebooks (.ipynb)
 resource catalogue (YAML) ---+          |  validated by scripts + CI
 review / status records -----+          v
                                  approved content --> [site generator] --> GitHub Pages / PDF
```
Single source of truth = Git. Generated artefacts (site, PDFs, rendered notebooks) are never committed to `main`.

## 2. Content production engine (as built in Milestone 1)
| # | Component | Form |
|---|---|---|
| 1 | Curriculum manifest | `curriculum/manifest.yaml` (modules, lessons, outcomes, projects, prerequisites, status, evidence); schema `schemas/manifest.schema.json`. Stable IDs `M01`, `M01-L01`, `OUT-M01-01`, `PRJ-M01` |
| 2 | Lesson brief template | `templates/lesson-brief.md` (YAML front matter, `schemas/brief.schema.json`) |
| 3 | Lesson Markdown template | `templates/lesson.md` (9-part standard; `schemas/lesson.schema.json`) |
| 4 | Notebook template | `templates/notebook.ipynb` (Colab badge, setup, worked example, tagged exercise cells, quiz, summary) |
| 5 | Exercises and quiz | `templates/exercises.yaml` (ids, levels, reference solutions), `templates/quiz.yaml` (5 questions); checks are inline `assert` cells, no helper module (works offline in Colab) |
| 6 | Resource catalogue | `resources/catalogue.yaml`, `schemas/resource-catalogue.schema.json` (s5) |
| 7 | Project brief + rubric | `templates/project-brief.md`, `templates/project-rubric.yaml` (`schemas/rubric.schema.json`) |
| 8 | Authoring skill and agents | `.claude/skills/lesson-writer/`, `.claude/agents/*.md` |
| 9 | Review checklists | `templates/review-educational.md`, `templates/review-technical-qa.md`, `templates/release-checklist.md` |
| 10 | Validation tools | `tools/kb/` (s4), tests in `tests/` |
| 11 | Status tracking | manifest `status` + `evidence` (s3); `kb status-report` |
| 12 | Contributor workflow | `CONTRIBUTING.md`, `docs/AUTHORING_GUIDE.md`, `docs/MAINTENANCE.md`, issue/PR templates |

## 3. Lesson lifecycle (D-016; implemented in `tools/kb/status.py`)
`proposed -> brief_draft -> brief_approved -> drafted -> checks_passed -> edu_review_passed -> qa_passed -> owner_review_passed -> beta_completed -> published`, plus `needs_changes` (entered from drafted or later, left back to drafted).
Evidence lives in the lesson's manifest entry (`authoring`, `evidence.*`). The validator rejects: a status without its evidence; a reviewer equal to the author; an owner review whose recorded content hash no longer matches the lesson files; a published lesson with unpublished prerequisites or unverified resources; and (in CI) a status that skips steps.

## 4. Validation tools (built in Milestone 1: `tools/kb/`, `PYTHONPATH=tools python -m kb <command>`; tests in `tests/`)
| Command | Checks |
|---|---|
| `validate-curriculum` | schema; unique IDs/paths; lesson numbering and module membership; outcomes defined and covered; benchmark mapping rules; prerequisite references and acyclic graph; duration range; status evidence (D-016), reviewer != author, owner identity, content hash; no lesson files before drafting; published-lesson rules; project references |
| `validate-lessons` | brief: front matter schema, 13 sections, consistency with manifest, resource verification (error once approved); lesson.md: schema, sections, 3 exercise levels, 3-5 mistakes, Colab link, image alt text and files, heading order, placeholders, 2-3 resource links matching the catalogue, objectives identical to the brief; quiz: 5 questions, valid answers, every objective assessed, predict-output answers executed; exercises: levels, unique ids, solutions compile |
| `validate-notebooks [--execute]` | nbformat validity, python3 kernelspec, `kb.lesson_id`, Colab badge to this exact file/repo/branch, cleared outputs, pinned installs, secrets, image alt text, paired exercise cells; `--execute` runs in a fresh kernel (per-cell timeout) |
| `test-exercises`, `run-lessons` | every check fails on its starter and passes with the reference solution; `run-lessons` does this for changed (or `--all`) lessons |
| `validate-resources [--check-urls]` | catalogue rules (s5); link check with retries, redirect recording, transient failure = `needs_recheck`, 404/410 = `candidate-dead` |
| `validate-templates` | template structure |
| `scan-secrets`, `privacy-check` | credential patterns; private paths untracked and ignored, local denylist terms, e-mail addresses |
| `check-transitions`, `changed`, `status-report`, `hash-lesson` | one-step status changes vs a git base; changed-file plan; status table; owner-review hash |
`validate-all` runs everything except notebook execution and URL checks; it does run quiz predict-output snippets (`KB_NO_EXEC=1` / `make validate-safe` skips them for untrusted branches).

## 5. Resource catalogue schema (Agent 2; revised by P1-25 for acceptance condition C2)
Required fields: `id`, `title`, `provider`, `url`, `kind`, `topics`, `level`, `languages`, `cost_access`, `requires_account` (true / false / null = not observed), `license` (SPDX id, `proprietary`, `unknown` or `custom:<name>`), `reuse` (`link-only | adapt-with-attribution | redistribute-with-attribution | redistribute | unknown`), `attribution`, `license_checked`, `url_checked`, `url_check_method`, `status`, `evidence` (licence evidence); optional `url_scope` (`page | site-root | repository`), `redirect_url`, `license_url`, `lessons`, `notes`.
`status` vocabulary: `url-and-licence-verified` (live URL fetched and licence confirmed) - `licence-source-verified` (licence confirmed from the project's source repository; live page NOT fetched) - `unverified` - `needs_recheck` - `dead`. Helpers `licence_confirmed()` and `fully_verified()` in `tools/kb/resources.py`.
Rules enforced by `kb validate-resources`: licence-source-verified needs `license_checked`, evidence and a known licence; url-and-licence-verified also needs `url_checked` and `url_check_method`; unverified entries cannot claim a URL check; `open-licence` needs a recorded licence; unknown/proprietary licences are link-only; reuse with attribution needs an attribution string; `redistribute` only for public-domain licences; free-with-account needs `requires_account: true`. **Approving a brief and publishing a lesson require `url-and-licence-verified` resources.**

## 6. Repository structure (proposed; created in Milestone 1 unless noted)
```
free-ai-ml-knowledge-base/
  README.md  CLAUDE.md  MASTER_PROMPT.md   (present now)
  LICENSE (MIT)  LICENSE-CONTENT (CC BY-SA 4.0)  NOTICE  CONTRIBUTING.md  CODE_OF_CONDUCT.md  SECURITY.md
  docs/                      (present: Phase 0 docs; governance/project memory)
    inputs/BUILD_PLAN.md     (original, unchanged)
  curriculum/ manifest.yaml   (modules, lessons, outcomes, projects in one file)
  content/  m00-foundations/ m01-python-fundamentals/ ...  each lesson: brief.md + lesson.md + notebook.ipynb + quiz.yaml + exercises.yaml
  resources/ catalogue.yaml
  templates/ ...
  tools/kb/ validators;  tests/ (pytest, with a toy fixture lesson)
  kb.yaml  Makefile  pyproject.toml  requirements-dev.txt
  docs/public/BUILD_PLAN.public.md   (sanitised public plan; the private original stays untracked)
  schemas/ *.schema.json
  site/ (Milestone 3: generator config only)
  .github/ workflows/ ISSUE_TEMPLATE/ PULL_REQUEST_TEMPLATE.md
  .claude/ skills/lesson-writer/  agents/{educational-reviewer,technical-qa,notebook-engineer,resource-researcher}.md
```
Notebooks are co-located with their lesson so a lesson change touches one directory (enables changed-file CI and keeps each task's context small).

## 7. Site (Milestone 3)
Generated from the manifest + content; framework per ADR-0002 after a spike (see `phase0/05-technology-comparison.md`). Requirements: nav from manifest, search, notebook rendering, Colab links, responsive/accessible theme, PDF per module, GitHub Pages deploy from a protected branch. No database, backend, auth, analytics or payments.

## 8. CI/CD overview (details in QUALITY_GATES.md)
PR: changed-file validation. Nightly/weekly: full notebook execution + link/resource recheck. Release: full gates + human approval + deploy. Deployment is separate from PR checks.

## 9. Constraints from this environment
No remote, GitHub MCP not connected, Colab and most websites unreachable, PyPI and raw.githubusercontent.com reachable. The validators and notebook execution are tested locally; GitHub Actions, Pages and Colab behaviour remain unproven until the first approved push.
