# Third-party licences

## Pyodide 314.0.7 (vendored in `vendor/pyodide/`, git-ignored; recreate with `../fetch_vendor.sh`)
- Licence: MPL-2.0, as stated by `"license": "MPL-2.0"` in `vendor/pyodide/package.json`.
- Full text: `pyodide-MPL-2.0.txt` (SPDX licence-list text from
  https://raw.githubusercontent.com/spdx/license-list-data/main/text/MPL-2.0.txt,
  sha256 `66a3107d5ad6a058aab753eaac2047ccb2ed0e39465dd0fe5844da3e300d5172`).
- The npm tarball contains no LICENSE or NOTICE file, so this file set is the attribution that ships with the runner.
- The files are redistributed unmodified (checksums in `../vendor.sha256`). Source of Pyodide: https://github.com/pyodide/pyodide

## CPython and the Python standard library (inside `pyodide.asm.wasm` and `python_stdlib.zip`)
- Believed to be under the Python Software Foundation licence (PSF-2.0). What can be verified from the files in `vendor/`:
  `python_stdlib.zip` contains source files whose headers mention the Python Software Foundation (28 matching lines), but the zip
  contains no licence or copying file, and `package.json` / `pyodide-lock.json` give no licence for CPython.
- The PSF licence text is therefore NOT bundled here: to verify and add before shipping.
- The WebAssembly binary may contain other components (Emscripten runtime, C libraries): their licences were not inspected. To verify before shipping.
