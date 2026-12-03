# Browser Python runner (prototype, task C3-PROTO)

A static page that runs learner Python in the browser with self-hosted Pyodide 314.0.7 (Python 3.14.2),
inside a Web Worker. No server-side execution, no login, no CDN, no API key, no analytics.
It is for the pilot lesson M01-L01 (standard library only). It does NOT support the full ML curriculum.

## Run it
```bash
# 1. populate vendor/ (git-ignored): downloads pyodide@314.0.7 from npm and verifies vendor.sha256 (fails on mismatch)
prototypes/browser-runner/fetch_vendor.sh
# 2. serve (from the repo root)
python3 -m http.server -d prototypes/browser-runner 8000    # open http://localhost:8000/
```
(Pyodide 314 ships `pyodide.asm.mjs`, not `pyodide.asm.js`.) Licence texts: `THIRD_PARTY_LICENSES/`.

## Lazy loading (opt-in exception to the 500 KB page budget, D-039)
Opening the page loads only about 11.5 KB (4 files, about 4.9 KB gzip); NO Python runtime. The status line says
"Python is not loaded yet. Pressing Run downloads about 6 MB once (then cached)." The first Run click creates the worker and
loads Pyodide (status "Downloading and starting Python ... N s"). The 5 s code timeout starts only after the runtime is ready,
so loading never counts toward it. Later runs reuse the worker; after Stop/timeout the worker is re-created and reloads the runtime
from the HTTP cache (needs long-lived `Cache-Control` on `vendor/`).
Runtime size (gzip -9): 6.35 MB; brotli: 5.47 MB; raw 13.55 MB.

## Files
- `index.html`, `style.css`, `app.js` (UI), `runner.js` (PyRunner + exercise definitions), `worker.js` (Pyodide worker)
- `test_runner.mjs`: Playwright end-to-end test incl. lazy-load assertions. `NODE_PATH=$(npm root -g) node prototypes/browser-runner/test_runner.mjs`
- `test_throttled.mjs`: gzip static server + CDP network (1.6 Mbps, 150 ms) and 4x CPU throttling; measures page-open bytes, first Run, second run, timeout.
- `fetch_vendor.sh`, `vendor.sha256`: reproducible, checksummed vendor/. `THIRD_PARTY_LICENSES/`: MPL-2.0 text and notes.

## Behaviour
- Timeout 5 s (code only, not loading): the worker is terminated and re-created (about 2 s reload from cache). Stop does the same.
- Each run starts with a fresh namespace. Output is cut at about 20,000 characters.
- Exercise mode: starter with `...`, check snippet with `assert` and a hint (same convention as the notebooks).
- `input()` raises a friendly error.

## Limitations
First Run downloads about 6.4 MB with gzip (13.5 MB uncompressed); standard library only; no `input()`;
no threads or network from Python; needs a modern browser with WebAssembly and module workers; memory is
limited by the browser tab; Python 3.14 here versus 3.12 in Colab/CI.
Serve with long-lived `Cache-Control` for `vendor/` in production (python's http.server sends none).
