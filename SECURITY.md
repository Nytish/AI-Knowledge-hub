# Security policy

## Reporting a vulnerability

**Please do not report security problems in a public issue, pull request or Discussion.**

Report privately using GitHub's **private vulnerability reporting**:

1. Open the repository's **Security** tab.
2. Choose **Report a vulnerability**.
3. Describe the problem, the affected files, and how to reproduce it.

Only the maintainers can see the report. We aim to acknowledge it within 7 days and will tell you
what we plan to do. Please give us reasonable time to fix it before you share details publicly.

There is no bug bounty. We are happy to credit you in the fix if you want to be credited.

## What counts as a security problem

- A secret, API key, token or password committed to the repository or stored in a notebook.
- Personal data (names, emails, IDs) committed to the repository.
- A notebook or script that runs harmful or unexpected code, or downloads from an untrusted source.
- A CI workflow problem that could expose tokens or let untrusted code gain write access.
- A link in the course that now leads to malware or a phishing page.

Ordinary content mistakes (wrong answer, broken link) are not security problems.
Please report those with a normal **Content error** issue.

## Supported versions

Only the latest version on the default branch is supported.

## How we protect learners and contributors

- **No secrets in notebooks.** Optional API keys are read with Colab Secrets or `getpass`, never typed into code.
- **No paid or keyed services are required.** Module 6 always has a no-key or local path.
- **Secret scanning.** `python -m kb scan-secrets` and `python -m kb privacy-check` run in CI.
- **Untrusted code runs without secrets.** Notebooks from pull requests run in CI jobs with no
  secrets and a time limit.
- **Pinned dependencies** are reviewed on a schedule (see [docs/MAINTENANCE.md](docs/MAINTENANCE.md)).
- **No analytics, no tracking, no learner accounts.**

## If you accidentally committed a secret

1. **Revoke or rotate the secret immediately** with the service that issued it. This matters most.
2. Report it privately as described above.
3. Do not try to hide it with a new commit; the old value stays in Git history.
   Maintainers will decide how to clean the history.
