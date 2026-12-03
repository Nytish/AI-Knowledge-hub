#!/usr/bin/env python3
"""PreToolUse(Edit|Write) guard. Exit 2 blocks writes into docs/inputs/ and .private/ (and review-archives/)."""
from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import block, is_private_rel, project_root, read_event  # noqa: E402


def main() -> int:
    ev = read_event()
    ti = ev.get("tool_input") or {}
    fp = ti.get("file_path") or ti.get("notebook_path") or ""
    if not fp:
        return 0
    root = project_root()
    cwd = Path(ev.get("cwd") or root)
    p = Path(os.path.expanduser(fp))
    p = (p if p.is_absolute() else cwd / p).resolve()
    try:
        rel = p.relative_to(root).as_posix()
    except ValueError:
        rel = p.as_posix()  # outside the repo: still refuse private-looking paths
    if is_private_rel(rel):
        block(f"BLOCKED by guard_paths: writing to '{rel}' is not allowed (docs/inputs/, .private/ and review-archives/ are private and read-only for agents).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
