"""Notebook validation, clean execution, and exercise testing (starter must fail its check; solution must pass)."""
from __future__ import annotations

import copy
import os
import re
from pathlib import Path

from .common import Report, load_yaml
from .security import scan_text

COLAB_RE = re.compile(r"https://colab\.research\.google\.com/github/([^/\s]+)/([^/\s]+)/blob/([^/\s]+)/(\S+?\.ipynb)")
PIP_RE = re.compile(r"^\s*[!%]\s*pip\s+install\s+(.*)$", re.M)
STARTER = "kb:starter:"
CHECK = "kb:check:"
MAX_BYTES = 1_000_000


def _tags(cell) -> list[str]:
    return list(cell.get("metadata", {}).get("tags", []))


def exercise_cells(nb) -> tuple[dict[str, list[int]], dict[str, list[int]]]:
    starters: dict[str, list[int]] = {}
    checks: dict[str, list[int]] = {}
    for i, c in enumerate(nb.cells):
        for t in _tags(c):
            if t.startswith(STARTER):
                starters.setdefault(t[len(STARTER):], []).append(i)
            elif t.startswith(CHECK):
                checks.setdefault(t[len(CHECK):], []).append(i)
    return starters, checks


def validate_notebook(path: Path, root: Path, lesson_id: str | None = None, template: bool = False,
                      config: dict | None = None) -> Report:
    import nbformat

    r = Report(f"notebook {path}")
    where = str(path)
    if path.stat().st_size > MAX_BYTES:
        r.warn("notebook-size", where, f"{path.stat().st_size} bytes; keep notebooks small for low bandwidth")
    try:
        nb = nbformat.read(str(path), as_version=4)
        nbformat.validate(nb)
    except Exception as exc:  # nbformat raises several types
        r.error("nbformat", where, f"invalid notebook: {str(exc)[:200]}")
        return r
    ks = nb.metadata.get("kernelspec", {})
    if ks.get("name") != "python3":
        r.error("kernelspec", where, "kernelspec.name must be 'python3' (Colab-compatible)")
    kbmeta = nb.metadata.get("kb", {})
    if not template and lesson_id and kbmeta.get("lesson_id") != lesson_id:
        r.error("notebook-lesson", where, f"metadata.kb.lesson_id should be {lesson_id}")
    if not nb.cells or nb.cells[0].cell_type != "markdown":
        r.error("colab-badge", where, "first cell must be a markdown cell with the Open in Colab badge")
    else:
        m = COLAB_RE.search(nb.cells[0].source)
        if not m:
            r.error("colab-badge", where, "first cell has no Open in Colab link")
        elif not template:
            cfg = config or {}
            want_path = str(path.resolve().relative_to(root.resolve())) if path.resolve().is_relative_to(root.resolve()) else None
            if want_path and m.group(4) != want_path:
                r.error("colab-badge", where, f"Colab link points to {m.group(4)}, expected {want_path}")
            repo = cfg.get("repository", "")
            if repo and "OWNER" not in repo and f"{m.group(1)}/{m.group(2)}" != repo:
                r.error("colab-badge", where, f"Colab link repository {m.group(1)}/{m.group(2)} != {repo}")
            if cfg.get("default_branch") and m.group(3) != cfg["default_branch"]:
                r.error("colab-badge", where, f"Colab link branch {m.group(3)} != {cfg['default_branch']}")
    for i, c in enumerate(nb.cells):
        cw = f"{where}#cell{i}"
        scan_text(c.source, cw, r)
        if c.cell_type == "code":
            if c.get("outputs") or c.get("execution_count") is not None:
                r.error("outputs-not-cleared", cw, "commit notebooks with outputs cleared (CI produces outputs)")
            for m in PIP_RE.finditer(c.source):
                pkgs = [p for p in m.group(1).split() if not p.startswith("-")]
                for p in pkgs:
                    if "==" not in p:
                        r.error("unpinned-install", cw, f"pin '{p}' with ==<version>")
            if "drive.mount(" in c.source:
                r.warn("drive-mount", cw, "Google Drive mount needs an account; keep it optional")
            if re.search(r"(?m)^\s*import\s+google\.colab|from\s+google\.colab", c.source) and "try:" not in c.source:
                r.warn("colab-only", cw, "guard google.colab imports with try/except so the notebook runs elsewhere")
        if c.cell_type == "markdown":
            for m in re.finditer(r"!\[([^\]]*)\]\(([^)]+)\)", c.source):
                if not m.group(1).strip():
                    r.error("image-alt", cw, f"image {m.group(2)} has no alt text")
    starters, checks = exercise_cells(nb)
    for ex in sorted(set(starters) | set(checks)):
        if len(starters.get(ex, [])) != 1 or len(checks.get(ex, [])) != 1:
            r.error("exercise-cells", where, f"exercise '{ex}' needs exactly one starter and one check cell")
        elif starters[ex][0] > checks[ex][0]:
            r.error("exercise-cells", where, f"exercise '{ex}': check cell comes before starter cell")
    if not template:
        ex_file = path.parent / "exercises.yaml"
        if ex_file.exists():
            defined = {e["id"] for e in (load_yaml(ex_file) or {}).get("exercises", [])}
            for ex in defined - set(starters):
                r.error("exercise-cells", where, f"exercise '{ex}' from exercises.yaml has no starter cell")
            for ex in set(starters) - defined:
                r.error("exercise-cells", where, f"starter cell '{ex}' not defined in exercises.yaml")
    r.stats = {"cells": len(nb.cells), "exercises": len(starters)}
    return r


def execute(nb, cwd: Path, timeout: int = 300, allow_errors: bool = True):
    from nbclient import NotebookClient

    nb = copy.deepcopy(nb)
    # One thread per math library: avoids OpenMP/BLAS/torch oversubscription that made notebooks 50x slower on a
    # busy machine (RV-M05 QA). The kernel subprocess inherits these variables.
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ.setdefault(var, "1")
    client = NotebookClient(nb, timeout=timeout, kernel_name="python3", allow_errors=allow_errors,
                            resources={"metadata": {"path": str(cwd)}})
    client.execute()
    return nb


def _errors(cell) -> list[str]:
    return [f"{o.get('ename')}: {o.get('evalue')}" for o in cell.get("outputs", []) if o.get("output_type") == "error"]


# Notebooks in which even check cells must not fail (project reference solutions, D-071).
STRICT_NOTEBOOK_NAMES = {"reference-solution.ipynb"}
# Project starters: every check cell must fail while the `...` placeholders are untouched (D-071).
STARTER_NOTEBOOK_NAMES = {"starter.ipynb"}


def run_notebook(path: Path, timeout: int = 300) -> Report:
    """Execute a notebook top to bottom in a fresh kernel. Check cells may fail (starters are unsolved)."""
    import nbformat

    r = Report(f"execute {path}")
    nb = nbformat.read(str(path), as_version=4)
    try:
        out = execute(nb, path.parent, timeout=timeout)
    except Exception as exc:
        r.error("execution", str(path), f"{type(exc).__name__}: {str(exc)[:200]}")
        return r
    strict = path.name in STRICT_NOTEBOOK_NAMES  # a reference solution must pass every check
    starter = path.name in STARTER_NOTEBOOK_NAMES  # an untouched project starter must fail every check
    for i, c in enumerate(out.cells):
        is_check = any(t.startswith(CHECK) for t in _tags(c))
        if c.cell_type == "code" and _errors(c) and (strict or not is_check):
            r.error("cell-error", f"{path}#cell{i}", "; ".join(_errors(c))[:300])
        if starter and c.cell_type == "code" and is_check and not _errors(c):
            r.error("weak-check", f"{path}#cell{i}", "check cell passes on the untouched starter; it cannot tell work from no work")
    return r


def test_exercises(lesson_dir: Path, timeout: int = 300) -> Report:
    """Prove each exercise check is meaningful: it fails on the starter and passes on the reference solution."""
    import nbformat

    r = Report(f"exercise test {lesson_dir}")
    nb_path, ex_path = lesson_dir / "notebook.ipynb", lesson_dir / "exercises.yaml"
    for p in (nb_path, ex_path):
        if not p.exists():
            r.error("missing-file", str(p), "required for exercise testing")
    if r.errors:
        return r
    nb = nbformat.read(str(nb_path), as_version=4)
    exercises = {e["id"]: e for e in load_yaml(ex_path)["exercises"]}
    starters, checks = exercise_cells(nb)
    try:
        as_given = execute(nb, lesson_dir, timeout)
    except Exception as exc:
        r.error("execution", str(nb_path), f"{type(exc).__name__}: {str(exc)[:200]}")
        return r
    for i, c in enumerate(as_given.cells):
        if c.cell_type != "code":
            continue
        is_check = any(t.startswith(CHECK) for t in _tags(c))
        if not is_check and _errors(c):
            r.error("cell-error", f"{nb_path}#cell{i}", "non-check cell fails on starter code: " + "; ".join(_errors(c))[:200])
    for ex, idx in checks.items():
        if not _errors(as_given.cells[idx[0]]):
            r.error("check-too-weak", ex, "check passes on the unsolved starter code")
    solved = copy.deepcopy(nb)
    for ex, idx in starters.items():
        if ex in exercises:
            solved.cells[idx[0]].source = exercises[ex]["solution"]
    try:
        out = execute(solved, lesson_dir, timeout)
    except Exception as exc:
        r.error("execution", str(nb_path), f"solution run: {type(exc).__name__}: {str(exc)[:200]}")
        return r
    for i, c in enumerate(out.cells):
        if c.cell_type == "code" and _errors(c):
            tag = next((t for t in _tags(c) if t.startswith((CHECK, STARTER))), f"cell{i}")
            r.error("solution-fails", tag, "; ".join(_errors(c))[:300])
    r.stats = {"exercises_tested": len(checks)}
    return r
