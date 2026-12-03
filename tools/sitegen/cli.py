"""Command line: python -m sitegen build | pdf | offline | weight"""
from __future__ import annotations

import argparse
from pathlib import Path

from kb.common import REPO_ROOT


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="sitegen", description="Build the website, PDFs and the offline bundle.")
    ap.add_argument("--root", default=str(REPO_ROOT), help="repository root (default: this repository)")
    ap.add_argument("--build-dir", default=None, help="output directory (default: <root>/build)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="generate build/site_src and run mkdocs build (strict) -> build/site")
    b.add_argument("--no-pdf", action="store_true", help="skip the module PDFs (module pages then have no PDF link)")
    b.add_argument("--require-runtime", action="store_true",
                   help="fail if the Pyodide runtime is not bundled (use for deploys; run fetch_vendor.sh first)")
    sub.add_parser("pdf", help="module PDFs with WeasyPrint -> build/pdf/<module>.pdf")
    o = sub.add_parser("offline", help="offline ZIP -> build/offline/free-ai-ml-knowledge-base-offline.zip")
    sub.add_parser("weight", help="page weight report for build/site")
    args = ap.parse_args(argv)
    root = Path(args.root)
    build_dir = Path(args.build_dir) if args.build_dir else root / "build"

    from . import build as b_mod, offline as off_mod, pdf as pdf_mod, report as rep_mod
    if args.cmd == "pdf":
        made = pdf_mod.build_pdfs(root, build_dir / "pdf")
        for p in made:
            print(f"wrote {p} ({p.stat().st_size} bytes)")
        return 0 if made else 1
    if args.cmd == "build":
        pdf_dir = None
        if not args.no_pdf:
            pdf_mod.build_pdfs(root, build_dir / "pdf")
            pdf_dir = build_dir / "pdf"
        res = b_mod.build_site(root, build_dir, pdf_dir=pdf_dir)
        if args.require_runtime and not res.runtime_bundled:
            print("error: the Pyodide runtime is not bundled; run prototypes/browser-runner/fetch_vendor.sh first")
            return 1
        for w in res.warnings:
            print("note:", w)
        print(f"generated {len(res.pages)} pages in {res.src}; site in {res.site_dir}")
        text = rep_mod.write_report(res.site_dir, build_dir / "reports")
        print(text)
        return 0
    if args.cmd == "offline":
        path = off_mod.build_offline(root, build_dir)
        print(f"wrote {path} ({path.stat().st_size} bytes)")
        return 0
    if args.cmd == "weight":
        print(rep_mod.write_report(build_dir / "site", build_dir / "reports"))
        return 0
    return 2
