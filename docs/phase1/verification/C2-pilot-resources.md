# C2 -- Pilot resource verification sheet (M01-L01)

Decision D-033: the pilot brief stays pending until **both** URLs are independently checked **in a browser** by the
Project Owner (or a person the owner designates). A licence check is **not** proof that a live page is accessible.

**What is already known (licence only):** both entries are `licence-source-verified`. Their licences were read from the
projects' public source repositories on 2026-11-19 and re-confirmed by Audit B. **Not known:** no live page has been
opened from the build environment (blocked hosts), so every "browser check" field below is empty on purpose.

**How to record a check:** open the URL in a normal browser *without signing in* (ideally a private window, and also
on a phone if possible) and fill in the fields. Then send the filled sheet back. The catalogue will then be updated to
`url-and-licence-verified` with `url_checked: <date>` and `url_check_method: "owner browser check"`, and
`kb validate-resources` will be re-run.

---

## Resource 1 -- RES-PYDOCS-TUTORIAL-INTRO

| Field | Known now (source) | Browser check (owner) |
|---|---|---|
| Exact URL | `https://docs.python.org/3/tutorial/introduction.html` (catalogue) | |
| Page opens? | not observed | yes / no; HTTP error or redirect target: |
| Correct destination / chapter | page source `Doc/tutorial/introduction.rst`, heading "An Informal Introduction to Python" (from the CPython repository) | heading seen: · sections on numbers, text (strings), lists present? |
| Free of payment? | public documentation (inferred) | yes / no |
| Account required? | not observed (`requires_account: null`) | none / required for: |
| Suitable for Python beginners? | covers numbers, text and lists; Audit B: "good go-deeper; terse for absolute beginners" | owner judgement: |
| Licence / redistribution | PSF License v2 for documentation; code examples dual PSF-2.0 / 0BSD. Derivative works allowed if PSF copyright notice and licence are kept. **Planned use: link only** | licence page `https://docs.python.org/3/license.html` opens? |
| Notes | the `/3/` path always shows the latest Python 3 version; the page can change between Python releases | Python version shown on the page: |

## Resource 2 -- RES-PY4E-BOOK-CH02

| Field | Known now (source) | Browser check (owner) |
|---|---|---|
| Exact URL | catalogue holds the **site root** `https://www.py4e.com/`. The chapter-2 page URL is **unknown**. Candidate to try: `https://www.py4e.com/html3/02-variables` (**unconfirmed guess** based on the source file name `book3/02-variables.mkd`; may not exist) | exact chapter-2 URL found: |
| Page opens? | not observed | yes / no |
| Correct destination / chapter | chapter source `book3/02-variables.mkd`, headings "Variables, expressions, and statements", "Values and types", "Variables" | chapter title seen: |
| Free of payment? | free to access (inferred from the public repository) | yes / no |
| Account required? | not observed; reading is expected to need none, the site's autograder may need a login | reading: none / required · exercises/autograder: |
| Suitable for Python beginners? | written for complete beginners; Audit B: "very good M01-L01 fit" | owner judgement: |
| Licence / redistribution | **CC BY-NC-SA 3.0** (book preface). NonCommercial is incompatible with this project's CC BY-SA 4.0, so **link only: no copying or adapting** | licence statement visible on the site? |
| Notes | link to the chapter, not the site root, once confirmed | |

## Result (to be completed after the check)
| Resource | Outcome | Catalogue status after | Date | Checked by |
|---|---|---|---|---|
| RES-PYDOCS-TUTORIAL-INTRO | PASS: page opens (200), correct chapter, free, no account, PSF-2.0 footer observed | url-and-licence-verified | 2026-11-20 | independent AI agent, headless Chromium, no sign-in (D-041) -- not a human check |
| RES-PY4E-BOOK-CH02 | PASS with note: chapter URL https://www.py4e.com/html3/02-variables (200), correct chapter, free, reading needs no account; site footer says CC BY 4.0 but book source says CC BY-NC-SA 3.0 -> stricter licence recorded, link-only (D-042) | url-and-licence-verified | 2026-11-20 | same |

Full evidence and screenshots: `C2-browser-check.md`, `screenshots/`. The owner may still repeat the check by hand; a
human check would be recorded with `url_check_method: "owner browser check"`.

If either page fails, the brief must replace it with another catalogue resource that passes the same checks (the
lesson needs 2-3 resources).
