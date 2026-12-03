# Authoring guide (style and teaching conventions)

Applies to everyone who drafts lessons: volunteers, the Project Owner and AI agents (`.claude/skills/lesson-writer`).

## Voice and language
- Write for a motivated beginner anywhere in the world, often reading in their second language.
- Short sentences (aim for under 20 words). One idea per paragraph. Active voice. Second person ("you").
- Define every technical term the first time it appears, in plain words. Avoid idioms, slang and cultural references
  that need local knowledge to understand.
- Be honest about difficulty and limits ("this is easier on a laptop", "this result can vary").
- Spelling: one consistent variety of English per lesson; British spelling is the project default.

## Teaching pattern
Hook (why it matters) -> intuition in plain words and a picture -> worked example -> formal detail -> practice ->
check. One new idea at a time. Prefer concrete numbers to abstract symbols until the idea is clear.

## Examples (decision D-010)
- Use examples that make sense worldwide: weather, public transport, energy, retail, environment, health, sport.
- Keep India-context examples from the source plan (cricket, UPI payments, crop prices, railway data) where they
  help; they are welcome, not mandatory in every lesson.
- Across a module, mix regions so no group of learners always meets unfamiliar contexts.
- Use small, original or verified-licence data. Never use personal data.

## Code
- Python 3.10+ features only; standard library first; extra packages pinned (`==`).
- CPU-only by default; anything needing a GPU is marked optional. Runtime target: under 2 minutes per notebook.
- Fixed random seeds; no network access unless the lesson is about it and an offline path exists.
- No API keys required. For optional services, read keys with Colab Secrets or `getpass`, and always provide a
  no-key or local alternative.
- Readable names, short functions, comments explain *why*.

## Exercises and checks
- Three levels: warm-up (one idea), practice (combine ideas), challenge (small open problem, still checkable).
- Starter cells use `...` placeholders. Check cells use `assert` with a hint that teaches, then print "Correct!".
- Every check must fail on the starter and pass on the reference solution (`kb test-exercises`).

## Accessibility
- One `#` title; headings in order without skipping levels.
- Every image has meaningful alt text; every diagram also has a text explanation nearby.
- Never rely on colour alone. Code is text, never a screenshot.
- Keep pages light: small SVG diagrams, no autoplay media, no third-party scripts.

## Resources and honesty
- Link only catalogue resources with `status: verified`. Describe access honestly (free, free with account, ...).
- Never invent sources, links, numbers or quotes. Never imply affiliation with any institution.
