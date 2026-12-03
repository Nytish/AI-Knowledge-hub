# DevOps, CI and security guide

Work order WO-D1. Decisions: D-009 (CI scope), D-021 (tag-pinned actions), D-030 (opt-in pre-commit), D-052 (MkDocs site).

## Workflows (`.github/workflows/`)
| File | Trigger | What it does |
|---|---|---|
| `validate.yml` | PR, push to main, manual | pinned deps (dev + notebooks, CPU torch, pip cache); unit tests; `validate-all`; `check-transitions` (`--strict` on PRs); changed-file notebook execution (`kb run-lessons --base`); separate `site` job that builds the site only if `tools/sitegen` exists |
| `security.yml` | PR, manual | `kb scan-secrets`, `kb privacy-check` (blocking); `pip-audit` (report only, never fails on network errors) |
| `scheduled-full.yml` | Mondays 03:23 UTC, manual | all notebooks and exercises, link check (report), site build, `pip-audit` (report), secret scan of the working tree and the full git history |
| `deploy-pages.yml` | manual only | GitHub Pages deployment; see below |
| `dependabot.yml` | weekly | grouped pip and github-actions update PRs |

All workflows: `permissions: contents: read` by default, `persist-credentials: false`, job timeouts, concurrency groups, no secrets, safe for fork PRs. Event values are passed through `env:` rather than interpolated into shell.

## Enabling GitHub Pages deployment (owner, 5 steps)
Deployment is impossible by accident: it triggers only on `workflow_dispatch`, only on `main`, and only through the `github-pages` environment, where the owner approves each deployment (the earlier `PAGES_ENABLED` variable gate was removed, D-075).
1. Push the repository to GitHub and make sure `main` is the default branch (and, ideally, protected).
2. Settings, Pages: set Source to "GitHub Actions".
3. Settings, Environments, `github-pages`: add **Required reviewers** (yourself) and restrict deployment branches to `main`.
4. (No longer needed, D-075.) The `PAGES_ENABLED` variable is not used any more; to stop deployments, disable the `deploy-pages` workflow in the Actions tab.
5. Run the `deploy-pages` workflow from the Actions tab (Run workflow on `main`) and approve the environment prompt. It builds the site, runs `privacy-check` and `scan-secrets`, uploads and deploys.
Before step 4 the release checklist (`templates/release-checklist.md`, G3) must be complete and the owner approval recorded.

## Action pinning (D-021)
Actions are tag-pinned because SHAs cannot be looked up offline. Before going public, run once online with an authenticated `gh`: `scripts/pin_actions.sh --dry-run`, then `scripts/pin_actions.sh`, review `git diff .github/workflows`. Dependabot (github-actions) then keeps the SHAs current.

## Claude Code hooks (`.claude/settings.json`, scripts in `scripts/hooks/`)
Apply when Claude Code is opened in this repo. Scripts read the hook JSON on stdin; exit code 2 blocks (reason on stderr).
| Hook | Script | Behaviour |
|---|---|---|
| PreToolUse Bash | `guard_bash.py` | blocks `git push`; `git add` of `docs/inputs`, `.private`, `review-archives` (even `-f`); `git add -A`/`.` when private paths are not git-ignored; `rm -rf` of `/`, the repo root or a parent; any command printing `.private/denylist.txt` |
| PreToolUse Edit/Write | `guard_paths.py` | blocks writes into `docs/inputs/`, `.private/`, `review-archives/` |
| PostToolUse Edit/Write | `post_edit_check.py` | on the edited file only: lesson files run `kb validate-lessons <id>` (+ `validate-notebooks` for notebooks), manifest runs `validate-curriculum`, catalogue runs `validate-resources`, any text file runs `scan-secrets`; failures exit 2 so Claude sees them |
| Stop | `stop_gate.py` | warns (never blocks) if `docs/CONTEXT_HANDOFF.md` is older than the newest file in `curriculum/` or `content/` |
Limits: the guards parse commands heuristically (shell indirection such as `eval` or scripts can evade them); they complement, not replace, the orchestrator-only git rule and the pre-commit hook. Tests: `tests/test_hooks.py`.

## Verification status
Workflow YAML parses and passes `actionlint` (actionlint-py) locally; none of the workflows has run on GitHub yet (no remote).
