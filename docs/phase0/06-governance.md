# Licensing, attribution, privacy, security and accessibility (Milestone 0, deliverable K)

This is a working checklist, not legal advice. Legal questions go to the owner (and their own counsel where needed).

## Licensing and attribution
1. **Two licences, kept separate.** Educational content (Markdown, diagrams, notebook text) is CC BY-SA 4.0; original code (scripts, notebook code cells, tooling) is MIT. Each notebook mixes both, so every notebook and lesson carries an explicit licence notice (e.g. front matter field `license_content`, `license_code`) and the repo has `LICENSE` (MIT), `LICENSE-CONTENT` (CC BY-SA 4.0) and `NOTICE`/`ATTRIBUTION` files. *Owner check:* confirm the dual-licence wording for mixed notebooks; the plan states both licences but not how mixed files are labelled.
2. **ShareAlike has consequences.** CC BY-SA 4.0 content cannot absorb material under incompatible licences (e.g. CC BY-NC, CC BY-ND, all-rights-reserved). Material under CC BY or CC0 can be adapted with attribution; CC BY-SA adaptations must stay BY-SA. Compatibility is checked per resource before copying anything.
3. **Free is not open.** Resource catalogue records cost/access category *and* licence separately (taxonomy in ARCHITECTURE s5). NPTEL, StatQuest, vendor docs are generally free to access; none is assumed reusable.
4. **Linking vs copying.** Linking to a resource is generally lower-risk than reproducing it; copying/adapting/redistributing (including datasets) needs verified permission. Datasets need licence, source, and attribution recorded; data.gov.in-type government data may have its own licence terms (verify, Q9).
5. **Original writing only.** No copied slides, videos, notebooks or brochure text of the benchmark institution or any other (BP, MP s2). AI-drafted text is reviewed for verbatim reproduction of third-party text where practical (a limitation: reliable detection is not guaranteed; human review remains the control).
6. **Dependency licences.** Pin and list notebook dependencies; check licences of libraries that notebooks install (and of any model weights or embeddings used in Module 5B/6). No weights bundled in the repo.
7. **Contributor terms.** Contribution workflow states that contributions are licensed under the same terms (CC BY-SA 4.0 / MIT), using DCO sign-off or a CONTRIBUTING statement (decision at Milestone 1). Inbound = outbound avoids a CLA.

## Branding and the benchmark institution
- Never use the name, logo, or marks of IIT Roorkee/E&ICT in titles, navigation, metadata, or marketing.
- Permitted public wording: "covers topics of typical university AI/ML certificate programs" (BP). Do **not** publish "covers every outcome of `<named programme>`" claims; keep the mapping in internal docs, marked unverified.
- A syllabus-coverage statement, if ever published, requires the owner to supply and verify the syllabus (GAP-2).
- No certificate language implying credential equivalence; any certificate is deferred (Q3).

## Privacy
- No mandatory accounts; no learner registration; no analytics, no tracking cookies or third-party scripts in v1 (MP s8) -- including fonts/CDNs, which must be self-hosted or justified, because third-party requests leak IP addresses.
- Feedback/beta forms: collect the minimum (lesson ID, rating, free text); no names/emails unless voluntarily given; define retention and consent text in the form spec (GAP-5). Beta-learner identities are the owner's data and stay out of the repo.
- Giscus/Discussions require a GitHub account to comment, never to read.
- Capstone/portfolio: public demo recommended, never required (Q3).
- Repo hygiene: Q5 (private details in the build plan) must be resolved before publication; a secret and personal-data scan is a release gate.

## Security
- No secrets, tokens or private datasets in the repo; notebooks contain no embedded credentials. Pre-commit/CI secret scan (e.g. gitleaks) and a notebook-output stripper/checker.
- Notebooks that need API keys (Module 6) use Colab Secrets/`getpass`, with a mandatory no-key or local alternative.
- CI: least-privilege `GITHUB_TOKEN`, pinned action versions (by SHA), PR-from-fork workflows without secrets, deployment only from the protected branch after human approval; dependency pinning and a scheduled update review (Dependabot-style, owner merges).
- Notebook execution is untrusted-code execution: contributor notebooks run only in CI jobs with no secrets and a timeout.

## Accessibility (WCAG 2.2 AA as the working target; confirm)
Keyboard-complete navigation and skip links; semantic heading order; meaningful alt text and text equivalents for every diagram; contrast >= 4.5:1; no meaning by colour alone; captions/transcripts if videos ship; responsive layout down to ~320px; plain language (target a lower reading level for Module 0/1); notebook alt text conventions. Checked by automated scan (axe/pa11y/Lighthouse) plus a manual keyboard/screen-reader pass; automated scans do not prove accessibility.

## Low-bandwidth and low-cost-device
Page weight budget per lesson (proposed: <= 500 KB excluding notebook downloads; to calibrate in the prototype), no autoplay media, images with sizes and compression, PDF/offline per module, CPU-first notebooks with runtime estimates, GPU flagged optional.

## Human-review items (flag, not decide)
Owner's private pre-launch checks (owner only); dataset and resource licence edge cases; dual-licence labelling for mixed notebooks; any public claim about syllabus coverage; certificate wording; use of third-party model/API terms in Module 6.
