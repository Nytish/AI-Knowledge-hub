# V3 final report: local release candidate

Date: 2026-12-01. Contract: `MASTER_PROMPT_V3_AUTONOMOUS.md` (D-047). Role names only; no personal data.

**In one sentence:** the whole curriculum (58 lessons and 8 projects), the website, PDFs and offline copy, CI workflows,
security and privacy checks and Claude Code hooks are built and reviewed by AI agents, and tagged as a local release
candidate. **Nothing has been pushed, published or deployed**, and the human gates are still open.

## 1. What is done

| Area | Result | Evidence |
|---|---|---|
| Lessons | 58/58 `qa_passed`: each authored, gate-checked, given an educational review (Opus) and technical QA, revised, and independently confirmed. Reviewer is never the author. | `curriculum/manifest.yaml` evidence; `docs/agent-reports/RV-*` |
| Projects | 8/8 `reviewed`: 3 guided (PRJ-M01 to M03) and 5 portfolio (PRJ-M04, M05, M05B, M06, M07 capstone). Each has a brief, rubric, starter notebook and reference solution, with a review, revision and confirmation. | `projects/`; `docs/agent-reports/WO-P1*`, `RV-P1*` |
| Exercises | Every lesson exercise is proved: its check fails on the starter and passes on the reference solution (`kb test-exercises`). Every project reference passes every check, and every untouched project starter fails every check (D-071). | `make validate`, `kb run-lessons --all` |
| In-browser Python | Pyodide 314.0.7, self-hosted, lazy-loaded, for lessons that use only the standard library. | browser check |
| Website | MkDocs Material: search, learning path, module, lesson and project pages, rubric pages, notebook downloads, Colab buttons (repository placeholder). All 81 pages are under the 500 KB gzip budget (heaviest 458 KB with module PDF links, D-064). | `python -m sitegen build`, `weight` |
| PDFs and offline copy | 10 module PDFs; offline ZIP (11.6 MB) with working search over `file://`. | `sitegen pdf`, `sitegen offline` |
| Accessibility | axe WCAG 2 A/AA: 0 violations on 9 pages (light) and 8 pages (dark), after contrast and keyboard-scroll fixes (D-070). Skip link, focus outline, no sideways scrolling at 320, 768 and 1280 px. | `tools/sitegen/browser_check.mjs` |
| Privacy and security | No analytics, trackers or external requests (0 of 208 requests). `kb privacy-check` and `scan-secrets` run on every commit (pre-commit hook). Git history: 42 commits, 0 denylist matches in files or commit messages (only counts were printed). | hooks, `scripts/pre-commit` |
| CI/CD | Validate, security, scheduled-full and gated Pages deploy workflows. The deploy fetches the checksum-verified runtime and uploads `build/site` (D-072). | `.github/workflows/` (never run on GitHub) |
| Claude Code hooks | Bash guard, path guard (now also for MultiEdit and NotebookEdit), post-edit check, stop gate. | `.claude/settings.json`, `scripts/hooks/` |
| Final audit | Independent audit WO-Z1: **GO for a local release candidate**. 0 Critical; the 2 High (deploy) are fixed; the Medium findings are fixed or left to the owner (see section 3). | `docs/agent-reports/WO-Z1-final-audit.md` |

Checks at the release-candidate commit (2026-12-01): `make test` 224 passed, 1 skipped; `make validate` PASS (2 known warnings: one duplicate catalogue URL, the `OWNER` placeholder); `kb run-lessons --all` PASS (58 notebooks, every exercise proved; 328 s); all 16 project notebooks PASS; site build with the bundled runtime PASS; browser check ALL PASSED (47 checks, axe 0 violations). One unexplained single FAIL of `validate-lessons M05B-L02` in a confirmer batch run did not reproduce in 6 re-runs.

## 2. What was NOT verified (cannot be done here)
- **Google Colab:** no notebook was opened in Colab. Colab package versions are unverified, and the Colab buttons point
  to `OWNER/...` until the repository exists.
- **GitHub Actions:** the workflows have never run on GitHub. Local evidence is from Python 3.13; CI uses 3.12.
- **Real devices and assistive technology:** only headless Chromium was used. No phones, other browsers or screen
  readers.
- **Live resource URLs:** these were checked when the resources were verified (dates are in the catalogue), not
  rechecked at release.
- **Human gates (never recorded by AI):** the Project Owner's review of every lesson (`owner_review_passed`), beta
  learners (`beta_completed`; none have taken part and no feedback exists), and release approval.

## 3. What the Project Owner needs to do before going public
1. Review the lessons and projects (one fresh Colab run per lesson is suggested) and record `owner_review_passed`.
2. Run a beta with real learners.
3. **Private plan copy in `.git`:** an unreachable leftover copy of the private build plan sits in `.git/objects`. A
   push does not send unreachable objects, and the git bundle backup does not contain it. Remove it with
   `git reflog expire --expire-unreachable=now --all && git gc --prune=now`, or publish from a fresh clone. This step
   deletes data, so it is left to you (F-03).
4. Create the repository and replace the `OWNER` placeholder in `kb.yaml`. Pin actions to commit SHAs
   (`scripts/pin_actions.sh`, online). Add CODEOWNERS and branch protection. Then follow the 5 Pages steps in
   `docs/DEVOPS.md` and the release checklist (`templates/release-checklist.md`).
5. Optional cleanup: make the absolute local paths in docs and agent reports relative (F-10).

## 4. Decisions the owner may want to revisit
- D-069: PRJ-M02 cleans a synthetic "public-style" dataset, not a real portal dataset. A real dataset is a stretch
  goal.
- D-061/D-065: the local demo is the main path; Hugging Face Spaces is optional because Gradio Spaces need a paid plan.
- D-057: only synthetic data and the CC BY 4.0 scikit-learn/UCI datasets (iris, wine, breast cancer, digits) are used.
- Deferred to the backlog (D-059, D-072): the in-browser runner for stdlib-only M06 lessons; alternative learning
  routes; module pre/post assessments (`status: planned`); M07-L04 title wording; vendoring the theme's
  ResizeObserver polyfill.

## 5. Incidents during the autonomous run (all contained)
- One agent tried to call an archive-session tool, and the call failed. The backup verifier interrupted a session.
- One QA agent installed packages into the system Python instead of `.venv`. No repository files were affected.
- Shared scratch folder collision: an agent's script duplicated a setup block in M04-L03. It was found, removed and
  confirmed, and rule 10 (a private scratch folder per work order) was added.
- The final auditor ran `git fsck --lost-found`, which briefly wrote a copy of the dangling private blob into
  `.git/lost-found/`. The auditor deleted it about 3 seconds later. It was never staged or committed.
- Repeated usage-limit stops: work was committed and checkpointed, and the agents were resumed afterwards.

## 6. Release candidate and backup
- Local tag `v1.0.0-rc1` on branch `main` (no remote is configured).
- Backup in `/home/user/backups/`: a git bundle (all branches and tags), a ZIP of the tracked files, and a SHA-256
  manifest, verified after writing.
