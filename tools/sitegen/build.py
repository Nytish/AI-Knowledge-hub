"""Writes build/site_src/ (Markdown + assets), a generated mkdocs config, and runs `mkdocs build` in strict mode."""
from __future__ import annotations

import copy
import html
import io
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from kb.common import REPO_ROOT

from . import render
from .model import Site, load_site

SITE_DIR = Path(__file__).resolve().parents[2] / "site"  # mkdocs base config, overrides, css/js assets
PROTOTYPE = "prototypes/browser-runner"
IMAGE_SUFFIXES = {".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp"}


@dataclass
class Result:
    src: Path
    site_dir: Path
    config: Path
    pages: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    runtime_bundled: bool = False


def _write(src: Path, doc: str, text: str, res: Result) -> None:
    path = src / doc
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    res.pages.append(doc)


def vendor_dir(root: Path) -> Path:
    return root / PROTOTYPE / "vendor" / "pyodide"


def generate_sources(site: Site, src: Path, *, offline: bool = False, pdf_dir: Path | None = None) -> Result:
    """Write all page sources and assets under `src` (deleted first). Returns what was written."""
    root = site.root
    if src.exists():
        shutil.rmtree(src)
    src.mkdir(parents=True)
    res = Result(src=src, site_dir=src, config=src)

    # static assets of the site (css, runner UI) + the prototype's runner/worker
    (src / "assets" / "css").mkdir(parents=True)
    shutil.copy(SITE_DIR / "assets" / "css" / "extra.css", src / "assets" / "css" / "extra.css")
    (src / "assets" / "js").mkdir(parents=True, exist_ok=True)
    shutil.copy(SITE_DIR / "assets" / "js" / "a11y.js", src / "assets" / "js" / "a11y.js")
    runner_dir = src / "assets" / "runner"
    runner_dir.mkdir(parents=True)
    shutil.copy(SITE_DIR / "assets" / "js" / "ui.js", runner_dir / "ui.js")
    for name in ("runner.js", "worker.js"):
        shutil.copy(root / PROTOTYPE / name, runner_dir / name)
    vendor = vendor_dir(root)
    res.runtime_bundled = (not offline) and (vendor / "pyodide.mjs").exists()
    if res.runtime_bundled:
        shutil.copytree(vendor, runner_dir / "vendor" / "pyodide")
    licence = root / PROTOTYPE / "THIRD_PARTY_LICENSES" / "pyodide-MPL-2.0.txt"
    has_licence = licence.exists()
    if has_licence:
        (src / "assets" / "licenses").mkdir(parents=True)
        shutil.copy(licence, src / "assets" / "licenses" / "pyodide-MPL-2.0.txt")
    if offline:  # file:// search shim, vendored so nothing is requested from unpkg.com
        (src / "assets" / "vendor").mkdir(parents=True)
        for name in ("iframe-worker-shim.js", "iframe-worker-LICENSE.txt"):
            shutil.copy(SITE_DIR / "assets" / "vendor" / name, src / "assets" / "vendor" / name)
    if not res.runtime_bundled and not offline:
        res.warnings.append("Pyodide runtime not found in prototypes/browser-runner/vendor: runner shows 'runtime not bundled'")

    # pages
    _write(src, "index.md", render.home_page(site), res)
    _write(src, "learning-path.md", render.paths_page(site), res)
    _write(src, "modules/index.md", render.modules_index_page(site), res)
    pdfs = set()
    if pdf_dir and pdf_dir.exists():
        for p in sorted(pdf_dir.glob("*.pdf")):
            (src / "downloads" / "pdf").mkdir(parents=True, exist_ok=True)
            shutil.copy(p, src / "downloads" / "pdf" / p.name)
            pdfs.add(p.stem)
    for m in site.modules:
        _write(src, render.module_doc(m), render.module_page(site, m, m.dirname in pdfs), res)
        for l in m.lessons:
            text, warns = render.lesson_page(site, m, l, runtime_present=res.runtime_bundled, offline=offline)
            res.warnings.extend(warns)
            _write(src, render.lesson_doc(m, l), text, res)
            if l.available:
                folder = root / l.path
                dest = src / "modules" / m.dirname / l.dirname
                if l.has_notebook:
                    shutil.copy(folder / l.front_matter.get("notebook", "notebook.ipynb"), dest / "notebook.ipynb")
                for f in sorted(folder.iterdir()):
                    if f.suffix.lower() in IMAGE_SUFFIXES:
                        copy_image(f, dest / f.name)
    _write(src, "projects/index.md", render.projects_index_page(site), res)
    for p in site.projects:
        _write(src, render.project_doc(p), render.project_page(site, p), res)
        if p.available:
            dest = (src / render.project_doc(p)).parent
            for name in ("starter.ipynb", "reference-solution.ipynb"):
                if (root / "projects" / p.id / name).exists():
                    shutil.copy(root / "projects" / p.id / name, dest / name)
    notice = (root / "NOTICE.md").read_text(encoding="utf-8")
    _write(src, "about.md", render.about_page(site, notice, has_licence), res)
    return res


def mkdocs_config(site: Site, src: Path, site_out: Path, config_path: Path, *, offline: bool) -> dict:
    cfg = yaml.safe_load((SITE_DIR / "mkdocs.base.yml").read_text(encoding="utf-8"))
    cfg = copy.deepcopy(cfg)
    cfg["docs_dir"] = str(src.resolve())
    cfg["site_dir"] = str(site_out.resolve())
    cfg["theme"]["custom_dir"] = str((SITE_DIR / "overrides").resolve())
    cfg["nav"] = render.build_nav(site)
    if site.config.get("site_url"):
        cfg["site_url"] = site.config["site_url"]
    if offline:
        cfg["use_directory_urls"] = False
        cfg["plugins"] = [p for p in cfg["plugins"]] + ["offline"]
        cfg.setdefault("extra", {})["polyfills"] = ["assets/vendor/iframe-worker-shim.js"]
        cfg.pop("site_url", None)
    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text("# GENERATED by sitegen; do not edit.\n" + yaml.safe_dump(cfg, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return cfg


def run_mkdocs(config: Path, log: Path) -> None:
    proc = subprocess.run([sys.executable, "-m", "mkdocs", "build", "-f", str(config), "--strict", "--clean"],
                          capture_output=True, text=True, env={**__import__("os").environ, "NO_MKDOCS_2_WARNING": "1"})
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text(proc.stdout + proc.stderr, encoding="utf-8")
    if proc.returncode != 0:
        raise SystemExit(f"mkdocs build failed (see {log}):\n" + (proc.stdout + proc.stderr)[-3000:])
    bad = [ln for ln in (proc.stdout + proc.stderr).splitlines() if ln.startswith(("WARNING", "ERROR"))]
    if bad:
        raise SystemExit("mkdocs reported warnings (strict mode requires none):\n" + "\n".join(bad))


def build_site(root: Path | None = None, build_dir: Path | None = None, *, offline: bool = False,
               pdf_dir: Path | None = None, run: bool = True) -> Result:
    root = Path(root or REPO_ROOT)
    build_dir = Path(build_dir or root / "build")
    site = load_site(root)
    name = "site_offline" if offline else "site"
    src = build_dir / f"{name}_src"
    res = generate_sources(site, src, offline=offline, pdf_dir=pdf_dir)
    res.site_dir = build_dir / name
    res.config = build_dir / ("mkdocs-offline.yml" if offline else "mkdocs.yml")
    mkdocs_config(site, src, res.site_dir, res.config, offline=offline)
    if run:
        run_mkdocs(res.config, build_dir / "reports" / f"mkdocs-{name}.log")
        slim_search_index(res.site_dir)
    return res



_PRE_RE = re.compile(r"<pre\b.*?</pre>", re.S | re.I)
_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")
# Sections left out of search: quiz answers (no spoilers), runner interface text, and the note repeated on every lesson.
_SKIP_ANCHOR_RE = re.compile(r"#(self-check-quiz|kb-run|how-to-follow-this-lesson)")


def slim_search_index(site_dir: Path) -> None:
    """D-064: every page downloads the search index, so keep it small. Code blocks are dropped (learners search for
    ideas, and all code is in the notebooks), quiz/runner/boilerplate sections are skipped, and markup is reduced to
    plain text. Titles and locations are unchanged."""
    idx = site_dir / "search" / "search_index.json"
    if not idx.exists():
        return
    data = json.loads(idx.read_text(encoding="utf-8"))
    data["docs"] = [d for d in data.get("docs", []) if not _SKIP_ANCHOR_RE.search(d.get("location", ""))]
    for doc in data["docs"]:
        text = _PRE_RE.sub(" ", doc.get("text", ""))
        doc["text"] = _WS_RE.sub(" ", html.unescape(_TAG_RE.sub(" ", text))).strip()
    idx.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def copy_image(source: Path, dest: Path) -> None:
    """Copy a lesson image; PNGs are re-saved with a 256-colour palette when that is clearly smaller (charts lose
    nothing visible). The repository file is never changed."""
    if source.suffix.lower() != ".png":
        shutil.copy(source, dest)
        return
    try:
        from PIL import Image
        with Image.open(source) as im:
            if "A" in im.getbands():  # keep transparency
                quant = im.convert("RGBA").quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
            else:
                quant = im.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
            buf = io.BytesIO()
            quant.save(buf, format="PNG", optimize=True)
        if buf.tell() < source.stat().st_size * 0.9:
            dest.write_bytes(buf.getvalue())
            return
    except Exception:  # Pillow missing or an unusual PNG: keep the original
        pass
    shutil.copy(source, dest)
