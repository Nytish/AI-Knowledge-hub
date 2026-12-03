# Contributing

Thank you for helping. This project is a free AI/ML course for learners everywhere.
You do not need to be an expert to help. Clear bug reports and honest beta feedback are very valuable.

Please read the [Code of Conduct](CODE_OF_CONDUCT.md) before you take part.

## Contents

1. [Ways to contribute](#1-ways-to-contribute)
2. [How a lesson is made and who approves it](#2-how-a-lesson-is-made-and-who-approves-it)
3. [Local setup and validation](#3-local-setup-and-validation)
4. [Notebook rules](#4-notebook-rules)
5. [Resources and licences](#5-resources-and-licences)
6. [AI-assisted contributions](#6-ai-assisted-contributions)
7. [Licences of your contribution and DCO sign-off](#7-licences-of-your-contribution-and-dco-sign-off)
8. [Pull request checklist](#8-pull-request-checklist)
9. [Rules that always apply](#9-rules-that-always-apply)

## 1. Ways to contribute

| You want to... | Do this |
|---|---|
| Report a mistake in a lesson, notebook or quiz | Open a **Content error** issue |
| Tell us how a lesson felt to learn | Open a **Lesson feedback** issue, or join the beta (below) |
| Suggest a free learning resource or dataset | Open a **Resource suggestion** issue |
| Ask a question or discuss an idea | Use **GitHub Discussions** |
| Write or review a lesson | Open a Discussion first; a lesson starts from an approved brief |
| Improve tools, tests or docs | Open an issue, then a pull request |

**Beta testing.** Beta testers work through a lesson from start to finish and tell us what was unclear,
too slow or broken. Each lesson needs at least one completed beta run before it is published.
Ask in Discussions to join. You never need to share your real name or email.

**Privacy note.** Issues and Discussions are public and show your GitHub username. Please do not post
personal data (yours or anyone else's). All feedback is optional.

GitHub Discussions is the only community space for version 1. There is no Discord or Telegram.

## 2. How a lesson is made and who approves it

Every lesson is listed in `curriculum/manifest.yaml`, which is the single source of truth.
Each lesson moves through these statuses, in order:

```
proposed -> brief_draft -> brief_approved -> drafted -> checks_passed
 -> edu_review_passed -> qa_passed -> owner_review_passed -> beta_completed -> published
```

A lesson can move to `needs_changes` at any point after `drafted`. It then goes back through the checks.

| Step | Who does it | Evidence recorded in the manifest |
|---|---|---|
| Brief written (`brief_draft`) | Any contributor, using `templates/lesson-brief.md` | `brief.md` in the lesson folder |
| Brief approved | **Project Owner only** | approver and date |
| Lesson drafted | Author (person or AI-assisted, see section 6) | author recorded |
| Automated checks | CI and `make validate` | date, command, result |
| Educational review | A reviewer who is **not** the author (`templates/review-educational.md`) | reviewer and date |
| Technical QA | A reviewer who is **not** the author (`templates/review-technical-qa.md`) | reviewer and date |
| Owner review | **Project Owner only** | date and a content hash |
| Beta | At least one learner completes the lesson | count and date |
| Release / publish | **Project Owner only** (`templates/release-checklist.md`) | approver, date, version |

Important rules:

- **Every step needs recorded evidence.** A status without evidence fails validation.
- **The author can never review their own work.**
- **AI drafts are never approved automatically.** A human reviews every change.
- **Owner review is recorded as `by: project-owner` and stores a content hash** (`python -m kb hash-lesson <lesson-id>`). If the lesson
  changes after owner review, the hash no longer matches and the lesson must be reviewed again.

A lesson lives in `content/<module-dir>/<lesson-dir>/` and contains:
`brief.md`, `lesson.md`, `notebook.ipynb`, `quiz.yaml` and `exercises.yaml`.
Start from the files in `templates/`. Do not write a lesson before its brief is approved.

## 3. Local setup and validation

You need Python 3 and `make`.

```bash
make setup      # creates .venv and installs requirements-dev.txt
make test       # runs the test suite (pytest)
make validate   # runs every validator: PYTHONPATH=tools python -m kb validate-all
```

Reviewing someone else's branch on your own computer? Use `make validate-safe`: it skips running the small quiz code snippets (`KB_NO_EXEC=1`). CI runs everything in an isolated runner.

You can also run single checks (from the repo root, with `PYTHONPATH=tools`):

| Command | What it checks |
|---|---|
| `python -m kb validate-curriculum` | Manifest: IDs, paths, prerequisites, status evidence |
| `python -m kb validate-lessons` | Lesson structure, objectives, quiz size, resources |
| `python -m kb validate-notebooks [--execute]` | Notebook format, metadata, cleared outputs; `--execute` runs them |
| `python -m kb test-exercises <lesson-id>` | Each exercise check fails on the starter code and passes on the reference solution |
| `python -m kb validate-resources [--check-urls]` | Resource catalogue fields; `--check-urls` tests links |
| `python -m kb validate-templates` | Templates are complete and valid |
| `python -m kb scan-secrets` | No keys, tokens or passwords |
| `python -m kb privacy-check` | Private files stay untracked; no personal terms or e-mail addresses in public files |
| `python -m kb status-report` | Summary of lesson statuses |
| `python -m kb hash-lesson <lesson-id>` | Content hash used for owner review |
| `python -m kb changed --base <ref>` | Which lessons/files changed since `<ref>` |
| `python -m kb run-lessons [--base <ref> \| --all]` | Execute notebooks and test exercises of changed (or all) lessons |
| `python -m kb check-transitions --base <ref>` | Lesson status changes advance one step at a time |

**What CI does.** On a pull request, CI validates only the changed files and executes changed notebooks.
A weekly scheduled run executes all notebooks and rechecks all resource links.
There is no deployment workflow yet.

## 4. Notebook rules

- **CPU first.** Every notebook must run on a free CPU runtime (for example free Google Colab).
  A GPU may be offered as optional, never required.
- **Clear outputs** before you commit.
- **No secrets.** Never put API keys, tokens or passwords in a notebook. For an optional key,
  use Colab Secrets or `getpass`. Paid APIs are never required; Module 6 always has a no-key or local path.
- **Small data.** Use small datasets with a verified licence. Do not commit large data or model weights.
- **Pinned extras.** If a notebook installs extra packages, pin exact versions in the install cell.
- **Reproducible.** Set random seeds. The notebook must run top to bottom with no manual steps.
- Every exercise has a reference solution that passes its checks.

## 5. Resources and licences

- All resources are listed in `resources/catalogue.yaml`.
- **Free to access is not the same as open-licensed.** A free video or course may still forbid copying.
- **Verify the licence before use** (decision D-012). Record cost/access, licence, reuse permission,
  attribution, `license_checked` and `url_checked` dates and how you checked.
- Statuses: `url-and-licence-verified` (live URL and licence both checked), `licence-source-verified` (licence confirmed from the project's source repository only; live page not fetched), `unverified`, `needs_recheck`, `dead`. The dates `license_checked` and `url_checked` replace `last_checked`.
- A lesson brief can be approved, and a lesson published, only when all its resources are `url-and-licence-verified`.
- Linking is fine once the resource is `url-and-licence-verified`. Copying or adapting needs a compatible licence
  (for example CC BY, CC BY-SA or CC0) and attribution. Never copy material under NC, ND or
  all-rights-reserved terms into the course.
- Write original text. Do not paste slides, notes or text from other courses.
- If a link fails once, mark it `needs_recheck`, not `dead`.

## 6. AI-assisted contributions

AI tools are allowed. Please:

- **Say so** in the pull request (the template has a box for this) and name the tool type.
- **Check everything yourself**: facts, code, links and licences. AI tools invent sources and links.
- Make sure the text is original and not copied from another source.
- Remember: AI-drafted content is never approved automatically. A different human reviews it.

You are responsible for what you submit, whoever or whatever helped write it.

## 7. Licences of your contribution and DCO sign-off

This project uses "inbound = outbound" licensing (decision D-019):

- Educational content is licensed under **CC BY-SA 4.0** (see `LICENSE-CONTENT`).
- Original code is licensed under **MIT** (see `LICENSE`).
- Attribution and the no-affiliation statement are in `NOTICE.md`.

By contributing, you agree that your contribution is licensed under these same licences.
You certify this with a **Developer Certificate of Origin (DCO)** sign-off on every commit:

```bash
git commit -s -m "Fix typo in M01-L01 quiz"
```

This adds a line like `Signed-off-by: Your Name <your-address>` to the commit. It means you have the
right to submit the work under the project licences (see https://developercertificate.org/).
You may use the name and the GitHub-provided no-reply email address linked to your GitHub account.

## 8. Pull request checklist

Before you open a pull request:

- [ ] The change is small and focused (one lesson or one topic per PR if possible).
- [ ] `make test` and `make validate` pass locally (or you explain why not).
- [ ] Notebooks: outputs cleared, CPU-only, no secrets, small data, pinned extras.
- [ ] New resources are in `resources/catalogue.yaml` with `url-and-licence-verified` status before any brief or lesson that uses them is approved or published.
- [ ] You did not change a lesson's status to one you are not allowed to set.
- [ ] AI assistance is disclosed, and you checked the result yourself.
- [ ] Every commit is signed off (`git commit -s`).

The pull request template repeats this list.

## 9. Rules that always apply

- This project is **independent**. Never imply affiliation with, or endorsement by, any university,
  company or certification programme. Do not use any institution's name, logo or marks.
- No mandatory accounts for learners, no analytics, no tracking, no paid services.
- Public portfolios are always optional for learners.
- Feedback forms must not ask for names, emails or other personal data.
- Security problems: do not open a public issue. See [SECURITY.md](SECURITY.md).
- Maintenance schedule: see [docs/MAINTENANCE.md](docs/MAINTENANCE.md).

Questions? Ask in GitHub Discussions.
