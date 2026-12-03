#!/usr/bin/env bash
# (Re)creates vendor/pyodide/ from the npm package pyodide@314.0.7 and verifies every file
# against vendor.sha256. Fails (exit 1) on any mismatch and leaves vendor/ untouched in that case.
set -euo pipefail
VERSION=314.0.7
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FILES="pyodide.js pyodide.mjs pyodide.asm.mjs pyodide.asm.wasm python_stdlib.zip pyodide-lock.json package.json"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

( cd "$TMP" && npm pack "pyodide@$VERSION" --silent >/dev/null && mkdir x && tar xzf "pyodide-$VERSION.tgz" -C x )
mkdir -p "$TMP/stage/vendor/pyodide"
for f in $FILES; do cp "$TMP/x/package/$f" "$TMP/stage/vendor/pyodide/$f"; done

# verify in staging first (paths in vendor.sha256 are relative to this directory)
if ! ( cd "$TMP/stage" && sha256sum -c "$HERE/vendor.sha256" ); then
  echo "CHECKSUM MISMATCH: vendor/ not modified." >&2
  exit 1
fi
rm -rf "$HERE/vendor/pyodide"
mkdir -p "$HERE/vendor"
cp -p "$TMP/stage/vendor/pyodide/"* "$HERE/vendor/pyodide/" 2>/dev/null || { mkdir -p "$HERE/vendor/pyodide"; cp -p "$TMP/stage/vendor/pyodide/"* "$HERE/vendor/pyodide/"; }
( cd "$HERE" && sha256sum -c vendor.sha256 )
echo "vendor/pyodide ready (pyodide@$VERSION, checksums verified)."
