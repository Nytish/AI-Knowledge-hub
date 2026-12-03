"""Map changed files to the checks a pull request needs (changed-file validation, decision D-009)."""
from __future__ import annotations

import subprocess
from pathlib import Path

from .common import iter_lessons

FULL_TRIGGERS = ("tools/", "schemas/", "requirements", "kb.yaml", ".github/workflows/")


def changed_files(root: Path, base: str) -> list[str]:
    try:
        out = subprocess.run(["git", "-C", str(root), "diff", "--name-only", f"{base}...HEAD"],
                             capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError as exc:
        raise SystemExit(f"kb: cannot diff against '{base}': {exc.stderr.strip()[:200]}")
    return [l for l in out.splitlines() if l]


def plan(files: list[str], manifest: dict) -> dict:
    lessons = {l["path"]: l["id"] for _, l in iter_lessons(manifest)}
    touched: set[str] = set()
    for f in files:
        for p, lid in lessons.items():
            if f == p or f.startswith(p + "/"):
                touched.add(lid)
    full = any(f.startswith(FULL_TRIGGERS) for f in files)
    return {
        "lessons": sorted(touched),
        "notebooks_to_execute": sorted(touched),
        "execute_all_notebooks": full,
        "manifest_changed": "curriculum/manifest.yaml" in files,
        "resources_changed": any(f.startswith("resources/") for f in files),
        "docs_only": bool(files) and all(f.endswith(".md") and not f.startswith("content/") for f in files),
    }
