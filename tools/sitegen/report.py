"""Page weight report: bytes a reader downloads when opening each page, excluding the lazily loaded Python runtime."""
from __future__ import annotations

import gzip
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlparse

BUDGET_BYTES = 500 * 1024
LAZY_PREFIXES = ("assets/runner/vendor/", "assets/runner/runner.js", "assets/runner/worker.js")
ASSET_RE = re.compile(r"""<(?:link|script|img)\b[^>]*?\b(?:href|src)=["']([^"']+)["'][^>]*>""", re.I)
LINK_REL_RE = re.compile(r"""rel=["']([^"']+)["']""", re.I)


def _gz(data: bytes) -> int:
    return len(gzip.compress(data, 6))


def page_assets(site_dir: Path, page: Path) -> list[Path]:
    html = page.read_text(encoding="utf-8", errors="replace")
    found: list[Path] = []
    for m in ASSET_RE.finditer(html):
        tag = m.group(0)
        ref = m.group(1)
        if tag.lower().startswith("<link"):
            rel = (LINK_REL_RE.search(tag) or [None, ""])[1].lower()
            if not any(k in rel for k in ("stylesheet", "icon")):
                continue
        u = urlparse(ref)
        if u.scheme or ref.startswith("//") or not u.path:
            continue
        target = (page.parent / unquote(u.path)).resolve()
        try:
            rel_path = target.relative_to(site_dir.resolve()).as_posix()
        except ValueError:
            continue
        if rel_path.startswith(LAZY_PREFIXES) or not target.is_file():
            continue
        if target not in found:
            found.append(target)
    idx = site_dir / "search" / "search_index.json"
    if idx.exists() and idx not in found:
        found.append(idx)
    return found


def measure(site_dir: Path) -> list[dict]:
    # Resolve first: asset paths found in pages are absolute, so a relative build dir (as CI passes) must be too.
    site_dir = Path(site_dir).resolve()
    rows = []
    for page in sorted(site_dir.rglob("*.html")):
        rel = page.relative_to(site_dir).as_posix()
        if rel == "404.html":
            continue
        data = page.read_bytes()
        raw, gz = len(data), _gz(data)
        parts = []
        for a in page_assets(site_dir, page):
            b = a.read_bytes()
            raw += len(b)
            gz += _gz(b)
            parts.append(a.relative_to(site_dir).as_posix())
        rows.append({"page": rel, "raw": raw, "gzip": gz, "html": len(data), "assets": parts})
    return rows


def render(rows: list[dict]) -> str:
    worst = max(rows, key=lambda r: r["raw"])
    over = [r for r in rows if r["gzip"] > BUDGET_BYTES]
    over_raw = [r for r in rows if r["raw"] > BUDGET_BYTES]
    lines = ["# Page weight (reading pages; the lazily loaded Python runtime is excluded)", "",
             f"Budget: {BUDGET_BYTES // 1024} KB per reading page, judged on transfer size (gzip, what a reader downloads); raw bytes are shown too.",
             f"Pages measured: {len(rows)}. Heaviest: {worst['page']} at {worst['raw'] / 1024:.0f} KB raw, {worst['gzip'] / 1024:.0f} KB gzip.",
             f"Pages over budget (gzip): {len(over)}. Pages over {BUDGET_BYTES // 1024} KB uncompressed: {len(over_raw)}.", "", "| Page | HTML KB | Raw total KB | Gzip total KB |", "|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: -r["raw"])[:15]:
        lines.append(f"| {r['page']} | {r['html'] / 1024:.0f} | {r['raw'] / 1024:.0f} | {r['gzip'] / 1024:.0f} |")
    return "\n".join(lines)


def write_report(site_dir: Path, out_dir: Path) -> str:
    rows = measure(site_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "page-weight.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    text = render(rows)
    (out_dir / "page-weight.md").write_text(text + "\n", encoding="utf-8")
    return text
