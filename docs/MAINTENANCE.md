# Maintenance

How the course is kept correct, working and up to date after lessons are published.
Owner of this process: the Project Owner, with the maintainers.

## Schedule at a glance

| Task | How often | Who | How |
|---|---|---|---|
| Full CI run (all notebooks executed, all resource links rechecked) | Weekly (scheduled) and before each release | CI; maintainers triage | Scheduled workflow; locally `make validate`, `python -m kb validate-notebooks --execute`, `python -m kb validate-resources --check-urls` |
| Triage new issues | Weekly | Maintainers | Label, reproduce, assign |
| Fix reported content errors | Target: within 2 weeks of confirmation | Maintainers / contributors | Normal lesson pipeline |
| Dependency pin review | Monthly, and when the weekly run fails because of a dependency | Maintainers; Project Owner approves | Update pins, re-execute affected notebooks |
| Module 6 "current tools" pages review | Every 6 months | Maintainers; Project Owner approves | Check tools, prices, free tiers, terms, no-key path |
| Resource catalogue review | Weekly (automatic) plus a manual pass every 6 months | Maintainers | See "Resource rechecks" |
| Release | When a set of lessons is ready | Project Owner only | `templates/release-checklist.md` |

The 2-week fix time is a target, not a guarantee. This is a volunteer project.

## Weekly scheduled run

The scheduled run does not block the main branch. If it fails, maintainers open or update an issue.

1. Read the failure report.
2. Decide the cause: a dependency change, a dead or moved link, a changed dataset, or a real bug.
3. Fix it through a normal pull request. Any change to lesson content goes back through review
   (see "Changes to published lessons").

## Resource rechecks

- A link that fails once (timeout, server error, rate limit) is marked **`needs_recheck`**, not `dead`.
  Temporary failures are common, especially for learners in other regions.
- A resource becomes **`dead`** only after repeated failures across scheduled runs (at least two in a row)
  and a manual check.
- If a resource redirects, record the new URL in `redirect_url` and re-verify the licence.
- If the licence or access terms changed (for example, now paid, or now requires an account),
  update `cost_access`, `requires_account`, `license` and `reuse`, then check every lesson that uses it.
- Replace dead or no-longer-free resources with a verified alternative.
- Never mark a resource `verified` without recording how and when it was checked (decision D-012).

## Dependency pins

- Pins live in `requirements-dev.txt` and in each notebook's install cell.
- When updating a pin: re-execute every affected notebook (`python -m kb validate-notebooks --execute`)
  and run `make test`.
- Keep notebooks CPU-only and working on a free runtime.
- Check the licence of any new library.

## Module 6 "current tools" pages

AI tools change fast, so these pages are reviewed **every 6 months**:

- Are the tools still available? Are they still free or have a free tier?
- Have the terms of use changed?
- Does every example still have a **no-key or local path**? Paid APIs are never required.
- Are any API keys still handled only through Colab Secrets or `getpass`?
- Update the page's "last reviewed" date and record the review.

## Changes to published lessons

- Small fixes (typos, broken links) still go through a pull request and automated checks.
- Any change to lesson content changes its content hash (`python -m kb hash-lesson <lesson-id>`).
  The owner review hash then no longer matches, so the lesson needs **owner review again**.
- Larger changes move the lesson to `needs_changes` and back through the full pipeline
  (see [CONTRIBUTING.md](../CONTRIBUTING.md), section 2).

## Health check

Run `python -m kb status-report` to see which lessons are at which status and what evidence is missing.

## Out of scope for now

There is no deployment workflow yet. Website maintenance will be added when the site exists.
