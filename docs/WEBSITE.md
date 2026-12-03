# Website (D-052: MkDocs Material 9.8.2)

Content stays framework-neutral. `tools/sitegen/` reads `curriculum/manifest.yaml` and `content/` and writes Markdown to `build/site_src/`; MkDocs builds `build/site/`. `build/` is git-ignored. Nothing in `content/` is edited.

## Build
```bash
PYTHONPATH=tools .venv/bin/python -m sitegen build      # PDFs + site_src + mkdocs --strict -> build/site, page weight report
PYTHONPATH=tools .venv/bin/python -m sitegen build --no-pdf
PYTHONPATH=tools .venv/bin/python -m sitegen pdf        # build/pdf/<module>.pdf (WeasyPrint)
PYTHONPATH=tools .venv/bin/python -m sitegen offline    # build/offline/free-ai-ml-knowledge-base-offline.zip
PYTHONPATH=tools .venv/bin/python -m sitegen weight     # build/reports/page-weight.md
python -m http.server -d build/site 8000                # preview at http://127.0.0.1:8000/
```
mkdocs runs in strict mode; any warning fails the build. Checks: `.venv/bin/python -m pytest tests/test_sitegen.py` and, after a build and an offline build,
`NODE_PATH=$(npm root -g) node tools/sitegen/browser_check.mjs` (Playwright; add axe-core to NODE_PATH for the optional WCAG scan; screenshots go to `build/reports/shots/`).

## What is generated
- Pages: home, learning path, modules index, one page per module, one per lesson, projects index and one per manifest project, About (privacy, licences, NOTICE text).
- Lesson pages: `lesson.md` rendered; "At a glance" box (time, difficulty, prerequisites as links, objectives, review status); buttons Download notebook, Open in Google Colab (URL from `kb.yaml` `repository`; `OWNER` is kept until configured, and the page says the link is not active), and Try it in your browser.
- Lessons below status `drafted` are "coming soon" pages (title, status, prerequisites, planned objectives from the brief if present). No content is shown for them. Lessons not yet `published` carry a review-status note.
- Projects: `projects/<PRJ-ID>/brief.md` (+ `rubric.yaml`) are rendered when present; otherwise a coming-soon page. The folder does not exist yet.
- Navigation order comes from the manifest (`order`, lesson order).
- Source tweaks (content untouched): blank line inserted before lists that follow a paragraph (Python-Markdown requires it), `<details>` gets `markdown="1"`, external images become links (no third-party image requests).

## In-browser runner
Offered when the notebook imports only the standard library (AST scan, minus a conservative list of modules that cannot work in Pyodide; no pip/shell magics; optional `browser_runner: false` in a brief overrides) and the notebook has `kb:starter:<id>` / `kb:check:<id>` cells. Starter, check and task text come from the notebook; reference solutions are never shipped. It uses the prototype `runner.js`/`worker.js` (copied at build) and self-hosted Pyodide from `prototypes/browser-runner/vendor/pyodide` (run `prototypes/browser-runner/fetch_vendor.sh` first; if absent the runner says "runtime not bundled in this build"). The runtime loads only after the first Run; 5 s timeout, Stop, limits note, keyboard operable, output is `role=log aria-live=polite`. It does not run from `file://` or in the offline bundle (the page explains this).
Lessons whose text still says the runner is "not available yet" (M01-L01, option 2) need a content edit by the content owner.

## Privacy and accessibility
No analytics, cookies or third-party requests: system fonts (`font: false`), Material `privacy` plugin (mermaid/unpkg excluded), Pyodide self-hosted, `referrer: no-referrer`. Browser storage: Material's colour-scheme and search settings only. Skip link (Material), visible focus, contrast fixes found with axe-core, responsive 320/768/1280.

## Offline bundle
Second build with `use_directory_urls: false` + Material `offline` plugin; the `iframe-worker` shim (MIT) is vendored in `site/assets/vendor/` so file:// search needs no CDN. ZIP: `site/` (open `site/index.html`), `notebooks/`, `pdf/`, `README.txt`. No Pyodide runtime in it.

## Deploying (GitHub Pages; DevOps owns the workflow)
Build with `sitegen build`, publish the contents of `build/site/`. Set `site_url` in `kb.yaml` (optional key read by the generator) once the Pages URL is known. Serve `vendor/` with long-lived `Cache-Control` and gzip/brotli (the runtime is 13.5 MB raw, about 6 MB gzip); GitHub Pages sends gzip. Replace `OWNER` in `kb.yaml` (and lesson files) to activate Colab links. CI needs Python deps from `requirements-site.txt`; PDFs need WeasyPrint's system libraries (pango).

## Actual results (2026-11-20)
- `pytest tests/test_sitegen.py`: 22 passed (about 6 s). Whole suite: 215 passed, 4 failed in curriculum/catalogue/CLI validate tests (unresolved M04 resource ids, other agents' work; not site code).
- `sitegen build`: 81 pages, mkdocs strict, 0 warnings. `sitegen pdf`: M01 PDF, 13 pages (only modules with available lessons get a PDF). `sitegen offline`: 1.6 MB ZIP.
- `browser_check.mjs`: ALL PASSED (38 checks): 6 pages load, skip link first Tab stop, search "variables" returns the pilot, runtime not requested on page open, warm-up solution shows Correct!, hint on wrong answer, Stop and 5 s timeout work, no horizontal scroll at 320/768/1280, 0 external requests in 184 requests (served by `python -m http.server`), axe WCAG 2 A/AA 0 violations (home, lesson; light scheme in the script; light and dark checked by hand on 4 pages), offline copy opens from file:// with working search and no external requests.
- Page weight: heaviest page (pilot lesson) about 520 KB raw / 114 KB gzip; typical page about 450 KB raw / 98 KB gzip, mostly Material's CSS+JS and the search index. All pages are under 500 KB gzip; the pilot is over 500 KB uncompressed.
