# Quality gates and CI/CD design (deliverable J)

Status: G0-G2 checks are implemented in `tools/kb/` and wired into `.github/workflows/validate.yml` (G1) and `scheduled-full.yml` (G2); all run locally and pass. The workflows themselves have not run on GitHub yet (no remote). G3 is the human checklist `templates/release-checklist.md`.

## Gate levels
| Gate | When | Checks | Blocking? |
|---|---|---|---|
| G0 local/pre-commit | commit | schema + secret scan + notebook output policy on changed files | yes (fast) |
| G1 PR (changed-file) | every PR | curriculum/manifest validation; lesson structure on changed lessons; notebooks changed -> executed (timeout, pinned deps) + exercise checks; resource schema on changed entries; internal links on changed pages; site build on content/site changes; docs-only change skips notebook runs | yes |
| G2 scheduled full | weekly + before each release | execute ALL notebooks; recheck ALL resource URLs (record redirects; transient failure -> `needs_recheck`, 2 consecutive misses before `dead`); full link check; full site build; dependency drift report | opens issue, not auto-fail of main |
| G3 release | per release | G1+G2 green; human checklist below; owner approval recorded; then deploy | yes |

## Content "definition of done" (per lesson; MP s7 + BP DoD)
1. Notebook executes top-to-bottom in a clean pinned environment (CI) **and** is opened once in fresh Colab by owner/beta (manual, because Colab is not reachable from CI sandbox here).
2. Technical correctness reviewed; reference solutions pass exercise checks; quiz answers verified.
3. Resources/attribution verified: every resource the lesson lists is `url-and-licence-verified` in the catalogue (live URL and licence both checked, with `url_checked` and `license_checked` dates). `licence-source-verified` alone does not satisfy this item.
4. Independent educational review done (checklist, different agent/person than author).
5. Owner review done; 6. beta completion recorded where required (>= 1 learner per BP).
Structure: 3 measurable objectives, 3 exercise levels, 3-5 mistakes, 5-question quiz, 2-3 resources, 45-90 min. Status transitions per ARCHITECTURE s3 (D-016). Mapping to tools: structure/quiz/exercises `kb validate-lessons`; execution `kb validate-notebooks --execute`; exercise proof `kb test-exercises`; evidence and hashes `kb validate-curriculum`; steps `kb check-transitions`.

## Curriculum gates
unique IDs; references/paths resolve; prerequisite graph acyclic; every outcome maps to >=1 lesson, every lesson to >=1 outcome; every outcome has an exercise and assessment before `published`; no `published` lesson depends on an unpublished one; unverified syllabus mappings flagged in reports.

## Resource gates
cost/access label + licence + `license_checked` and `url_checked` dates + verification status present (`url-and-licence-verified`, `licence-source-verified`, `unverified`, `needs_recheck` or `dead`); a lesson brief can be approved, and a lesson published, only when all its resources are `url-and-licence-verified`; "open" only with a licence; datasets list licence and attribution; third-party content not copied without recorded permission.

## Notebook gates
valid nbformat; metadata incl. kernel and Colab badge; deterministic seeds; pinned installs; CPU runtime under a stated limit; no secrets (scan); no large data/weights; outputs policy (stored outputs are produced by the CI run, not hand-edited); every exercise has a passing reference solution and a failing "starter" check.

## Website gates (Milestone 3+)
build succeeds; internal links; nav equals manifest; search returns notebook text; accessibility scan (axe/pa11y) + manual keyboard pass; heading order/alt text; mobile layout at 320px; page-weight budget; PDF/offline artefact builds. A passing build is **not** evidence of educational quality (MP s13).

## Release checklist (human)
Owner approval recorded; licence/attribution review; no-affiliation wording check (D-017); privacy check (no tracking/third-party scripts); Q5 resolved if first public release; secret/PII scan; rollback plan; changelog.

## CI hygiene
Pinned dependencies and actions (SHA); timeouts; caching of pip and built artefacts; least-privilege tokens; no secrets on forked PRs; deploy workflow separate, restricted to protected branch with environment approval.
