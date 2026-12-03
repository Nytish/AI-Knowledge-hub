"""Offline bundle: the site built for file:// use (Material offline plugin, no directory URLs) + notebooks + PDFs."""
from __future__ import annotations

import zipfile
from pathlib import Path

from . import build as b_mod
from . import pdf as pdf_mod
from .model import load_site

README = """Free AI/ML Knowledge Base - offline copy
=========================================

1. Unzip this folder anywhere.
2. Open site/index.html in your browser (double-click it). Pages and search work without internet.
3. notebooks/ has every available lesson notebook (open with Jupyter). pdf/ has one PDF per module.

Not included in this copy: the in-browser Python runner (it needs the online site or a local web server).
Content is CC BY-SA 4.0; code is MIT. See the About page. This is an independent project.
"""


def build_offline(root: Path, build_dir: Path) -> Path:
    pdf_dir = build_dir / "pdf"
    if not list(pdf_dir.glob("*.pdf")):
        pdf_mod.build_pdfs(root, pdf_dir)
    res = b_mod.build_site(root, build_dir, offline=True, pdf_dir=pdf_dir)
    site = load_site(root)
    out = build_dir / "offline" / "free-ai-ml-knowledge-base-offline.zip"
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr("README.txt", README)
        for f in sorted(res.site_dir.rglob("*")):
            if f.is_file():
                z.write(f, "site/" + f.relative_to(res.site_dir).as_posix())
        for l in site.lessons:
            nb = root / l.path / "notebook.ipynb"
            if l.available and nb.exists():
                z.write(nb, f"notebooks/{l.dirname}.ipynb")
        for p in sorted(pdf_dir.glob("*.pdf")):
            z.write(p, f"pdf/{p.name}")
    return out
