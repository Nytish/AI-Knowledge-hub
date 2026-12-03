# Release checklist -- {{module or lesson ids}} · {{version}}

Approval to publish is given only by the Project Owner and recorded in `curriculum/manifest.yaml` (`evidence.release`).

- [ ] Every lesson in the release is `beta_completed` (or the owner recorded an explicit exception)
- [ ] `make test` and `make validate` pass on the release commit (paste the summary line)
- [ ] Scheduled full run (all notebooks executed, links rechecked) passed within the last 7 days
- [ ] Every linked resource and dataset has status `verified` and a licence compatible with how it is used
- [ ] Attribution present for every adapted or redistributed item (NOTICE.md, lesson footers)
- [ ] Public wording: no claim of affiliation with, or equivalence to, any institution or certificate
- [ ] `kb privacy-check` passes; private source material is not in the public tree; no personal data
- [ ] Accessibility: headings, alt text, keyboard navigation, mobile reading checked
- [ ] Changelog entry written; rollback plan noted
- [ ] Project Owner approval recorded (who, date, version)
