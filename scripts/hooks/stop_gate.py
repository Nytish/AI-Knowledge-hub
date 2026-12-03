#!/usr/bin/env python3
"""Stop hook: warn (never block) if docs/CONTEXT_HANDOFF.md is older than the newest change in curriculum/ or content/.
Warning goes to stderr with exit 0 (non-blocking); the script always exits 0."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import project_root, read_event  # noqa: E402


def newest_mtime(root: Path, dirs=("curriculum", "content")) -> tuple[float, str]:
    best, name = 0.0, ""
    for d in dirs:
        base = root / d
        if not base.exists():
            continue
        for f in base.rglob("*"):
            if f.is_file() and "__pycache__" not in f.parts and ".ipynb_checkpoints" not in f.parts:
                m = f.stat().st_mtime
                if m > best:
                    best, name = m, f.relative_to(root).as_posix()
    return best, name


def main() -> int:
    read_event()
    root = project_root()
    handoff = root / "docs" / "CONTEXT_HANDOFF.md"
    newest, name = newest_mtime(root)
    if newest and (not handoff.exists() or handoff.stat().st_mtime < newest):
        print(f"WARNING (stop_gate): docs/CONTEXT_HANDOFF.md is older than the newest change ({name}). "
              "Update the handoff before ending the session.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
