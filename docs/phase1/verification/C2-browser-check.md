# C2 browser check (Python beginner resources)

**This is an automated headless-browser check performed by an AI agent (Claude), not a human check.** A human should still confirm tone and suitability.

## Method
- Playwright, headless Chromium 157.0.8103.78, fresh context per page, no cookies, no sign-in. Viewports 1280x900 and 390x844, deviceScaleFactor 1.
- Run 2026-11-20, about 12:21-12:25 UTC. Page text, headings and footers below were extracted from the rendered DOM; quotes are verbatim.
- Screenshots: `docs/phase1/verification/screenshots/` (each page has `-desktop.png` and `-mobile.png`).

## 1. Python Tutorial, "An Informal Introduction to Python"
- **Final URL:** https://docs.python.org/3/tutorial/introduction.html (HTTP 200, no redirect)
- **Title / h1:** "3. An Informal Introduction to Python — Python 3.15.2 documentation" / "3. An Informal Introduction to Python"
- **Headings:** h2: "3.1. Using Python as a Calculator", "3.2. First Steps Towards Programming". h3: "3.1.1. Numbers", "3.1.2. Text", "3.1.3. Lists". Numbers, text/strings and lists are all covered.
- **Free of payment:** yes. No price, paywall or subscription UI. The only "price" keyword hit is page body text (not a purchase prompt). The footer asks for donations to the PSF ("Please donate."), which is optional.
- **Account required:** no. Opened with no sign-in. No login prompt and no cookie banner seen.
- **Suitability:** The official tutorial section is aimed at readers who can already run an interpreter, and starts with interactive calculator, number, string and list examples. Good beginner reference, a little terse for a total novice.
- **Licence (footer, verbatim):** "© Copyright 2001 Python Software Foundation. This page is licensed under the Python Software Foundation License Version 2. Examples, recipes, and other code in the documentation are additionally licensed under the Zero Clause BSD License. See History and License for more information."
- **Licence page** https://docs.python.org/3/license.html (HTTP 200, h1 "History and License"): "Python software and documentation are licensed under the Python Software Foundation License Version 2." and "Starting with Python 3.8.6, examples, recipes, and other code in the documentation are dual licensed under the PSF License Version 2 and the Zero-Clause BSD license."
- **Screenshots:** screenshots/py-intro-desktop.png, py-intro-mobile.png, py-license-desktop.png, py-license-mobile.png
- **Verdict: PASS.** Redistribution terms: PSF License v2 for text, plus 0BSD for code. Reuse needs the PSF licence terms (copyright notice kept); this check does not interpret them legally.

## 2. Python for Everybody (py4e.com), chapter 2
Path followed: https://www.py4e.com/ (h1 "Python for Everybody") -> "Book" (https://www.py4e.com/book; lists "Free: PDF, HTML, EPUB") -> "HTML" link https://www.py4e.com/html3 -> chapter menu entry "Chapter 2: Variables".
- **Exact chapter-2 URL:** https://www.py4e.com/html3/02-variables (HTTP 200, final URL identical)
- **Navigation caveat:** the site's HTML link https://www.py4e.com/html3 answers 301 to `http://www.py4e.com/html3/` (plain http). From this sandbox the plain-http host did not resolve (ERR_NAME_NOT_RESOLVED), so I opened the https form with trailing slash, https://www.py4e.com/html3/ (HTTP 200, h1 "Python for Everybody", 16-chapter menu "Chapter 1: Introduction" ... "Chapter 16: Data Vizualization"). Plain-http failure may be a sandbox limit, not a site fault. Use the https URLs above.
- **Title / h1:** title "PY4E - Python for Everybody" / h1 "Variables, expressions, and statements"
- **h2s:** Values and types; Variables; Variable names and keywords; Statements; Operators and operands; Expressions; Order of operations; Modulus operator; String operations; Asking the user for input; Comments; Choosing mnemonic variable names; Debugging; Glossary; Exercises. First text: "Values and types", first code `>>> print(4)`.
- **Free of payment:** yes. Home page: "This web site is building a set of free materials, lectures, book and assignments to help students learn how to program in Python." Book page: "Free: PDF, HTML, EPUB". No paywall seen on the chapter page.
- **Account required:** no for reading. Chapter page rendered with no sign-in. Home page says: "If you log in to this site you have joined a free, global open and online course. You have a grade book, autograded assignments, discussion forums, and can earn badges for your efforts." Login is optional.
- **Suitability:** Written explicitly for beginners ("Python for Everybody"); chapter 2 covers values, variables, statements, operators, string operations and input, with exercises and a glossary.
- **Licence:** Home page bottom text, verbatim: "Copyright Creative Commons Attribution 4.0 - Charles R. Severance". Also: "...you could make your own copy of the course site, publish it and remix it any way you like." The same "Copyright Creative Commons Attribution 4.0 - Charles R. Severance" string appears in the chapter-2 page's DOM (found in outerHTML) but is NOT in its rendered visible text or in the raw server HTML, so a reader of the chapter page does not see a licence line (PARTIAL on chapter-level licence visibility). The licence applies to the book per the home page; CC BY 4.0 requires attribution.
- **Screenshots:** screenshots/py4e-home-desktop.png, py4e-home-mobile.png, py4e-toc-desktop.png, py4e-toc-mobile.png, py4e-ch02-desktop.png, py4e-ch02-mobile.png
- **Verdict: PASS (with notes).** Free, no account, correct chapter. Note: licence is stated on the home page, not visibly on the chapter page; and the site's own HTML link redirects to http.

## 3. Fallbacks
- Not needed for the browser check because py4e.com has an HTML chapter 2. No Playwright test was run on them.
- books.trinket.io (curl only, not browser): https://books.trinket.io/pfe/02-variables.html returned 301 to https://trinket.io/pfe/02-variables.html, and that final host did not connect from this sandbox (curl code 000). Unverified.
- https://allendowney.github.io/ThinkPython/chap02.html returned HTTP 200 via curl only. Unverified in the browser; no licence statement was extracted.

## Summary verdicts
| Resource | URL | Verdict |
|---|---|---|
| Python Tutorial ch.3 | https://docs.python.org/3/tutorial/introduction.html | PASS |
| Python for Everybody ch.2 | https://www.py4e.com/html3/02-variables | PASS (licence only on home page; site's HTML link redirects to http) |
