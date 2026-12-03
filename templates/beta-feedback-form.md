# Beta-learner feedback form -- specification

Purpose: measure lesson clarity and find where learners get stuck (build plan metrics), **without collecting personal data**.

## Questions (all optional except the lesson id)
1. Lesson id (e.g. M01-L01) -- required
2. How clear was this lesson? 1 (very unclear) to 5 (very clear)
3. Where did you get stuck? (free text: section, cell or exercise)
4. How long did it take you, roughly? (under 45 min / 45-90 / over 90)
5. Did every notebook cell run for you? (yes / no, with the error message)
6. Device used (laptop/desktop, tablet, phone) and where you ran the notebook (Colab, local Jupyter, other)
7. Anything else? (free text)

## Rules
- Do **not** ask for name, e-mail, age, location, employer, school or any other personal data.
- Tell learners not to paste personal information into free-text answers.
- Channels: the GitHub issue form `lesson-feedback.yml` (shows the author's GitHub username, so it is optional) or, if
  the Project Owner sets one up, an anonymous form. The chosen tool and its data retention must be recorded in
  docs/DECISIONS.md before use.
- Aggregate results (counts, averages) are recorded per lesson; raw free text stays out of the public repository
  unless the learner posted it publicly themselves.
- Metrics (build plan): clarity average >= 4.2; a lesson below 3.5 is rewritten. Never claim a target is met without data.
