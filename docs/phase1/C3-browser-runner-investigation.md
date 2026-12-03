# C3 browser-runner investigation (pilot M01-L01)

Date 2026-11-20. Prototype: `prototypes/browser-runner/` (README there). Status: investigation only, not part of the website.

## 1. Objective
Owner policy C3: (1) read/learn with no registration or install; (2) target: run Python in the browser with no Google account, preferably Pyodide; (3) optional Colab/local. Question: can a small static page run the pilot lesson's standard-library exercises with no login, no server-side execution, no API key, and clear limits shown to the learner?

## 2. Design
```
 static host (any)            browser tab
 index.html style.css  --->   app.js (UI, aria-live output)
 runner.js worker.js          runner.js  PyRunner --postMessage--> worker.js (Web Worker)
 vendor/pyodide/*  (same origin)                                     loadPyodide -> Python 3.14.2 (WASM)
                                      <-- stdout/stderr/result ---   run_user(code, check)
 timeout 5 s: PyRunner terminates the worker and starts a new one
```
- Pyodide `pyodide@314.0.7` from npm, self-hosted. Nothing is loaded from a CDN. CSP meta tag in the page: `default-src 'none'; script-src 'self' 'wasm-unsafe-eval'; connect-src 'self'; worker-src 'self'`.
- Learner code runs via `exec(compile(code, "<your code>"))` in a fresh dict per run. Tracebacks are reduced to the error line, the line number in the learner's code and the last line (highlighted), plus a type-mixing tip for `TypeError`.
- Exercise mode: starter with `...`, check snippet run in the same namespace; `AssertionError` text is shown as "Not yet. Hint: ...", success as "Correct!".

## 3. Files
`index.html`, `style.css`, `app.js`, `runner.js`, `worker.js`, `README.md`, `test_runner.mjs` (Node, because Python `playwright` is not installed). `vendor/` is git-ignored. Added `app.js` beyond the four files requested (UI glue).

## 4. Package and licence
`npm pack pyodide@314.0.7` (6,488,647 byte tarball). `package.json` says `"license": "MPL-2.0"`. The tarball has no LICENSE file (only README, d.ts, html consoles), so the licence text is not bundled: when shipping, add the MPL-2.0 text and a NOTICE entry (Pyodide's own licence file is in its GitHub repo; I did not fetch it). The Python stdlib and CPython inside are under PSF-2.0. MPL-2.0 is file-level copyleft: unmodified redistribution of the files is fine; the repo's CC BY-SA/own-licence content is unaffected. `pyodide-lock.json` info: python 3.14.2, emscripten 5.0.3, abi 2026_0.

## 5. Commands run and actual results
```
npm pack pyodide@314.0.7; tar xzf ...; cp {pyodide.js,pyodide.mjs,pyodide.asm.mjs,pyodide.asm.wasm,python_stdlib.zip,pyodide-lock.json,package.json} vendor/pyodide/
NODE_PATH=/opt/node22/lib/node_modules node prototypes/browser-runner/test_runner.mjs   (Chromium, 320x700 viewport)
```
Key output (ALL PASSED, 0 failed):
```
cold first run ms: 69 | page-load-to-ready ms: 2227 | output: "int\n"
PASS 1. type(x).__name__ prints int
warm-up starter -> "Not yet. Hint: city must be the text \"Lisbon\" (put it in quotes).\n"
PASS 2. warm-up / practice / challenge: check FAILS on starter and PASSES on solution ("Correct!")
PASS 2b. total_cost = 748 (int) rejected
TypeError: "before\nProblem on line 2 of your code:\nTypeError: can only concatenate str (not "int") to str\nTip: ..."
PASS 3b. input() gives friendly message; 3c. SyntaxError shown with line number
timeout run ms: 5045 "Stopped: your code ran longer than 5 seconds ..."
run after timeout (worker re-created) ms: 1989   PASS runner works after timeout
PASS 4b. Stop button recovers; 4c. print flood truncated (25,303 chars)
requests: 22 (10 on first load), all 127.0.0.1 local server -> PASS no third-party request, no page errors
tab order (idle): exercise > code > run ... ; while running: Run > stop    PASS aria-live, label, no horizontal scroll at 320 px
warm reload to ready ms: 1846
```
Also verified manually: `python3 -m http.server -d prototypes/browser-runner` serves `.mjs` (text/javascript) and `.wasm` (application/wasm) correctly and the page runs (output `int`).
The three exercises use the brief's exercise_plan: warm-up (Lisbon, 18.5, 7, False), practice (`float("249.50") * int("3") == 748.5`, float), challenge (commented broken line, `"Runs: " + str(45)`, runs still int). Solutions live in the test file.

## 6. Measurements (local loopback, headless Chromium, no throttling)
| Item | Value |
|---|---|
| First load, uncompressed bytes | 13,544,767 B (13.5 MB), 10 requests |
| Big files | pyodide.asm.wasm 9,598,218; python_stdlib.zip 2,545,637; pyodide.asm.mjs 1,250,344; pyodide-lock.json 119,077; own page code about 13.5 KB |
| First load, gzip estimate | wasm 3.56 MB + stdlib zip 2.50 MB (already compressed) + asm.mjs 0.26 MB + rest, about 6.4 MB (estimate, not measured over the wire) |
| Page load to "Ready." (cold, loopback) | 2.2 s |
| First run after ready | 69 ms; second run 59 ms |
| Warm reload to ready | 1.8 s (no cache headers set by the test server, so files were re-fetched) |
| Timeout recovery (worker rebuild) | about 2.0 s |
These are loopback numbers. On a 1 Mbit/s link, 6.4 MB is about 55 s and 13.5 MB (no compression) about 110 s. Not measured on a phone.

## 7. Privacy and security
- No server-side execution: the host serves static files only; learner code never leaves the tab (request log shows no POST, no third party). No cookies, no analytics, no API key.
- Same-origin only; suggested production CSP as in the page, as an HTTP header (also for `worker.js`): `default-src 'none'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self'; connect-src 'self'; worker-src 'self'; img-src 'self' data:; base-uri 'none'`. Tested working with the meta CSP in the page (`worker-src`/module worker fine).
- Learner code can only harm the learner's own tab: it runs in a worker without DOM access. Python `open()` sees only Pyodide's in-memory filesystem. The Python-side `urllib`/sockets do not work; `pyodide.http` could issue fetches, but `connect-src 'self'` blocks off-origin ones (not tested for Python-initiated fetch).
- Timeout: 5 s wall clock, worker terminated, so endless loops cannot freeze the page. Memory: not capped by us; a runaway allocation (`'x'*10**10`) is limited only by the browser and can crash the tab (not tested). Output is capped at about 20,000 characters.
- Supply chain: pin the exact version, record sha256 of the vendored files in the build step, and review before upgrading.

## 8. Limitations
- Size: 6.4 to 13.5 MB first load versus the plan's 500 KB page budget: about 13x to 27x over. It must be loaded lazily, only when the learner presses "Run", never on page view, and the lesson text must stay readable without it (level 1). Needs a clear "download about 6 MB" prompt, ideally a click-to-load button (the prototype loads on page open; change before use).
- Old or low-end phones: WebAssembly plus about 10 MB of memory for the interpreter; I did not test mobile browsers or CPU throttling. Needs a modern browser; show a fallback message otherwise (the page shows "Python could not start" only if the worker fails).
- No `input()`; standard library only here; no `time.sleep` friendliness (blocks the worker until timeout); no files or network.
- Python 3.14.2 here versus 3.12 in Colab/CI. For beginners the relevant differences are small: error messages are mostly the same (the "5" + 3 message is identical) but 3.14 adds more "Did you mean" suggestions and changes some SyntaxError texts, so exact error text in lessons should not be asserted. Features new after 3.12 (t-strings, deferred annotations, `except A, B`) would work here but fail in Colab/CI: the CI notebook run remains the source of truth, and exercises must stay 3.10+ compatible (as the brief says).
- Not tested: Safari/Firefox, screen readers (only automated aria checks), print-flood in slow browsers, concurrent tabs.

## 9. Later modules
`pyodide-lock.json` lists numpy 2.4.6, pandas 3.0.2, scikit-learn 1.8.0, matplotlib 3.10.8, scipy 1.18.0 and micropip 0.11.1 (cp314 wasm wheels). The wheels are not in the npm package (they would need to be fetched and self-hosted; sizes not measured), and NONE of this was run. PyTorch is not in the lock file and is not available in Pyodide, so deep-learning modules need Colab or a local install (level 3). No claim of curriculum support beyond M01 standard-library lessons. Datasets, plotting and long training are out of scope for a 5 s browser runner.

## 10. Recommendation: conditional GO for the M01-L01 pilot (level 2 only)
Works as measured: real execution, check-and-hint flow, errors, timeout, no third-party requests. Conditions:
1. Load Pyodide only on an explicit "Run" click, with the download size stated, and keep the lesson fully readable without it.
2. Serve with gzip/brotli and long-lived caching for `vendor/`; re-measure over the wire (target about 6 MB) and on a mid-range phone with throttling before publishing.
3. Add the MPL-2.0 licence text and a NOTICE entry; pin and checksum the vendored files.
4. Keep Colab/local as documented alternatives; CI notebook execution stays the authority for Python 3.12 behaviour.
5. Ask the owner whether a 6 MB first load is acceptable against the 500 KB page budget (the page itself stays small; the runtime is a separate lazy download).
6. Test Firefox/Safari and a screen reader before declaring level 2 supported.

## Hardening (C3-HARDEN)
Context: architect decision D-039 makes the runner an opt-in exception to the 500 KB page budget for reading pages, on the conditions below. All implemented in `prototypes/browser-runner/`. Python 3.14.2 / Pyodide 314.0.7; M01 standard library only; no ML-curriculum support claimed.

### H1. Lazy load
`PyRunner` no longer starts a worker in its constructor. Page open shows: "Python is not loaded yet. Pressing Run downloads about 6 MB once (then cached)." The first Run (or Check) click creates the worker and loads Pyodide; status shows "Downloading and starting Python (about 6 MB, first time only)... N s" (elapsed seconds; Pyodide gives no byte progress). Buttons are disabled while loading, the code timeout timer starts only after the runtime is "ready", so loading never counts toward the 5 s limit. Later runs reuse the worker. Stop/timeout terminate the worker and re-create it (runtime reloaded from the HTTP cache). Files changed: `runner.js`, `app.js`, `index.html`.

### H2. Licence
`THIRD_PARTY_LICENSES/pyodide-MPL-2.0.txt` (16,727 B) fetched from `https://raw.githubusercontent.com/spdx/license-list-data/main/text/MPL-2.0.txt`; sha256 `66a3107d5ad6a058aab753eaac2047ccb2ed0e39465dd0fe5844da3e300d5172`. `THIRD_PARTY_LICENSES/README.md` names Pyodide 314.0.7 / MPL-2.0 (from `package.json`). Verified in vendor/: `python_stdlib.zip` has no licence/copying file (0 matches) but its sources mention the Python Software Foundation (28 lines), and `pyodide.asm.wasm` contains the string once. PSF-2.0 for CPython/stdlib is therefore recorded as "believed, text not bundled: to verify before shipping"; licences of other components inside the wasm were not inspected (to verify).

### H3. Integrity
`vendor.sha256` (sha256 of the 7 vendored files) and `fetch_vendor.sh` (npm pack pyodide@314.0.7 into a temp dir, copy the 7 files, `sha256sum -c` in staging, only then replace `vendor/pyodide/`; exits 1 and leaves vendor/ untouched on mismatch). Proof:
```
$ prototypes/browser-runner/fetch_vendor.sh      -> 7 x OK, "vendor/pyodide ready (pyodide@314.0.7, checksums verified).", exit 0
$ (first line of vendor.sha256 corrupted)         -> "package.json: FAILED ... CHECKSUM MISMATCH: vendor/ not modified.", exit 1
```
The re-downloaded files matched the checksums recorded from the earlier copy (npm tarball is reproducible). `vendor.sha256` is untracked-by-me; the owner decides whether to commit it (vendor/ itself is git-ignored).

### H4. Real compressed sizes (bytes)
Commands: `gzip -9 -c FILE | wc -c` (CLI) and Node `zlib.brotliCompressSync` quality 11 (no `brotli` CLI, no Python brotli module).
| File | raw | gzip -9 | brotli q11 |
|---|---|---|---|
| pyodide.asm.wasm | 9,598,218 | 3,542,413 | 2,741,061 |
| python_stdlib.zip | 2,545,637 | 2,501,808 | 2,487,479 |
| pyodide.asm.mjs | 1,250,344 | 260,720 | 207,390 |
| pyodide-lock.json | 119,077 | 26,457 | 21,689 |
| pyodide.js | 18,912 | 7,499 | 6,759 |
| pyodide.mjs | 17,931 | 7,190 | 6,453 |
| package.json | 2,999 | 1,079 | 931 |
| TOTAL (7 files) | 13,553,118 | 6,347,166 (6.35 MB) | 5,471,762 (5.47 MB) |
(The Node gzip level 9 total was 6,399,307.) Only 5 of the files are requested at runtime (not package.json, not pyodide.js; see request list in H6), measured on the wire below. The "about 6 MB" in the UI is the gzip figure; without compression it would be 13.5 MB, so the host must serve gzip or brotli.

### H5. Throttled measurement
Command: `NODE_PATH=/opt/node22/lib/node_modules node prototypes/browser-runner/test_throttled.mjs`. Own Node static server (no deps), gzip -9 `Content-Encoding`, `Cache-Control: public, max-age=31536000, immutable` on `vendor/`. Fresh Chromium context; CDP `Network.emulateNetworkConditions` (latency 150 ms, down 1.6 Mbps = 200,000 B/s, up 0.75 Mbps) and `Emulation.setCPUThrottlingRate` 4. Throttling reached the worker's requests (effective speed about 183 KB/s).
| Measure | Result |
|---|---|
| Page open (load event) | 582 ms, 4 requests, 4,929 wire bytes (gzip); no pyodide/wasm/stdlib request |
| First Run click to first output | 34,993 ms (about 35 s); runtime wire bytes 6,392,062 |
| Output of first Run | "int", no timeout message (loading took 35 s, far above the 5 s code limit) |
| Second Run | 56 ms |
| Endless loop under throttling | stopped after 5,051 ms with the timeout message |
| Run after timeout (worker re-created, runtime from HTTP cache) | 62 ms after Ready; only 1,329 extra wire bytes (no re-download) |
| Total wire bytes of the whole session | 6,398,320 |
All 9 checks passed ("ALL PASSED"). Caveat: with cache-less hosting the worker re-creation would re-download 6.4 MB, so long-lived Cache-Control on `vendor/` is required. Brotli over HTTPS would cut the first-Run download to about 5.5 MB (not measured on the wire: Chromium does not use br over plain http). Real phone not tested; 4x CPU throttling is an approximation. Unthrottled loopback first Run took about 2.2 to 4.6 s (see test_runner).

### H6. Full original suite re-run
`NODE_PATH=/opt/node22/lib/node_modules node prototypes/browser-runner/test_runner.mjs` -> ALL PASSED, 0 failed. The old assertions are unchanged; the page-load steps now click Run first. New lazy assertions all PASS: 0a no pyodide/wasm/stdlib request before Run (page open = 4 requests: `/`, style.css, app.js, runner.js; 11,511 B uncompressed), 0b idle status text, 0c page-open bytes < 50 KB, 0d no worker before Run, 0e loading status shown after the first click, 0f wasm requested only after Run, 0g first Run output "int". Other numbers: first Run (load) to done 4.6 s unthrottled loopback, second run 60 ms, timeout 5,046 ms, run after timeout 2.5 s (worker rebuild without cache headers on that test server), warm reload + Run to ready 2.2 s. No third-party requests, no page errors.

### H7. Remaining open points
Owner/lead to verify the PSF-2.0 text and wasm-embedded component licences before shipping; Firefox/Safari, screen reader and a real mid-range phone are still untested; the status shows elapsed seconds only (no byte progress bar); CSP/headers and `Cache-Control` must be set by the real host.
