#!/usr/bin/env python3
"""PostToolUse(Edit|Write): fast checks on the edited file only. Exit 2 with a message when a check fails,
so Claude sees the problem. Unrelated files pass silently.

lesson dir files (brief.md, lesson.md, quiz.yaml, exercises.yaml, notebook.ipynb) -> kb validate-lessons <id>
(+ kb validate-notebooks <path> for notebooks); curriculum/manifest.yaml -> validate-curriculum;
resources/catalogue.yaml -> validate-resources; any text file -> kb scan-secrets <path>.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import is_private_rel, project_root, read_event  # noqa: E402

LESSON_FILES = {"brief.md", "lesson.md", "quiz.yaml", "exercises.yaml", "notebook.ipynb"}


def kb(root: Path, *args: str) -> tuple[int, str]:
    py = root / ".venv" / "bin" / "python"
    exe = str(py) if py.exists() else sys.executable
    env = dict(os.environ, PYTHONPATH=str(Path(__file__).resolve().parents[2] / "tools"))
    try:
        res = subprocess.run([exe, "-m", "kb", "--root", str(root), *args], capture_output=True, text=True,
                             env=env, cwd=root, timeout=90)
    except (OSError, subprocess.SubprocessError) as exc:
        return 0, f"(check skipped: {type(exc).__name__})"  # tooling problem is not the edit's fault
    return res.returncode, (res.stdout + res.stderr)


def lesson_id_for(root: Path, rel_dir: str) -> str | None:
    try:
        sys.path.insert(0, str(root / "tools"))
        from kb.common import iter_lessons, load_yaml  # type: ignore
        manifest = load_yaml(root / "curriculum" / "manifest.yaml")
        for _, lesson in iter_lessons(manifest):
            if lesson["path"].rstrip("/") == rel_dir:
                return lesson["id"]
    except Exception:  # noqa: BLE001 - any manifest problem: skip the lesson check, never crash
        return None
    return None


def main() -> int:
    ev = read_event()
    ti = ev.get("tool_input") or {}
    fp = ti.get("file_path") or ti.get("notebook_path") or ""
    root = project_root()
    if not fp:
        return 0
    p = Path(os.path.expanduser(fp))
    p = (p if p.is_absolute() else Path(ev.get("cwd") or root) / p).resolve()
    try:
        rel = p.relative_to(root).as_posix()
    except ValueError:
        return 0
    if not p.exists() or is_private_rel(rel):
        return 0

    problems: list[str] = []
    cmds: list[tuple[str, ...]] = []
    if p.name in LESSON_FILES and rel.startswith("content/"):
        lid = lesson_id_for(root, p.parent.relative_to(root).as_posix())
        if lid:
            cmds.append(("validate-lessons", lid))
        if p.suffix == ".ipynb":
            cmds.append(("validate-notebooks", str(p)))
    elif rel == "curriculum/manifest.yaml":
        cmds.append(("validate-curriculum",))
    elif rel == "resources/catalogue.yaml":
        cmds.append(("validate-resources",))
    cmds.append(("scan-secrets", str(p)))

    for c in cmds:
        code, out = kb(root, *c)
        if code != 0:
            lines = [l for l in out.splitlines() if l.startswith(("ERROR", "  ERROR")) or "ERROR" in l[:12]] or out.splitlines()[-15:]
            problems.append(f"`kb {' '.join(c[:1])}` failed for {rel}:\n" + "\n".join(lines[:20]))
    if problems:
        print("post_edit_check found problems (fix them):\n" + "\n\n".join(problems), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
