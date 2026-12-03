# Free AI/ML Knowledge Base

Free, practical AI and machine-learning education for everyone, worldwide: from zero background to building,
evaluating and demonstrating real projects. No registration, no paid services, CPU-friendly notebooks you can run
in Google Colab or locally.

> **Status (2026-11-30): local release candidate.** All 58 lessons are written and have passed AI educational review
> and technical QA (`qa_passed`); all 8 projects (3 guided, 5 portfolio including the capstone) are `reviewed`. The
> website, PDFs and offline copy build locally. **Nothing is published yet.** Still to come, by people: the Project
> Owner's review of every lesson, beta learners, and the decision to create the public repository and publish.

## What is here
| Path | Purpose |
|---|---|
| `curriculum/manifest.yaml` | The canonical curriculum: 10 modules, 58 lessons, 61 outcomes, 8 projects, prerequisites, status |
| `content/` | Lesson folders (brief, lesson, notebook, quiz, exercises) |
| `projects/` | Module projects: brief, rubric, starter and reference-solution notebooks |
| `site/`, `tools/sitegen/` | Website theme sources and the generator for the site, PDFs and offline copy (`python -m sitegen`) |
| `templates/` | Lesson, notebook, quiz, exercise, project, review and release templates |
| `resources/catalogue.yaml` | Free learning resources and datasets, with access conditions and verified licences |
| `schemas/` | JSON Schemas for every machine-readable file |
| `tools/kb/`, `tests/` | Validation tools and their tests |
| `.claude/` | Lesson-writer skill and specialist reviewer agents for AI-assisted drafting |
| `docs/` | Vision, architecture, quality gates, decisions, progress |

**Not included in this public repository:** the maintainer's internal working files (the prompts used to direct the
AI agents, the Claude Code project instructions and the AI review reports). Paths such as `docs/agent-reports/...` in
`curriculum/manifest.yaml` evidence and in the docs point to that private archive.

## Quick start for contributors
```bash
make setup      # create .venv and install pinned tools
make test       # run the test suite
make validate   # validate curriculum, resources, templates, lessons, secrets and privacy
```
See [CONTRIBUTING.md](CONTRIBUTING.md). Quality rules are in [docs/QUALITY_GATES.md](docs/QUALITY_GATES.md).

## Principles
Free access without registration. Beginner-first but correct. Every lesson has practice and assessment. Human review
of every lesson; AI drafts are never auto-approved. Low-bandwidth and low-cost-device aware.

## Licences
Content: CC BY-SA 4.0 (`LICENSE-CONTENT`). Code: MIT (`LICENSE`). See [NOTICE.md](NOTICE.md).
This project is independent and not affiliated with any institution.
