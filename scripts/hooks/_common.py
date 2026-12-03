"""Shared helpers for Claude Code hook scripts (stdlib only). Hook JSON arrives on stdin."""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

PRIVATE_PROBES = ("docs/inputs/", "review-archives/", ".private/")


def project_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    return Path(env).resolve() if env else Path(__file__).resolve().parents[2]


def read_event() -> dict:
    """Parse the hook JSON; malformed input yields {} (hooks never crash the session)."""
    try:
        data = json.loads(sys.stdin.read() or "{}")
    except (ValueError, OSError):
        return {}
    return data if isinstance(data, dict) else {}


def is_private_rel(rel: str) -> bool:
    rel = rel.replace("\\", "/")
    while rel.startswith("./"):
        rel = rel[2:]
    parts = rel.split("/")
    return (".private" in parts or "review-archives" in parts or rel.startswith("docs/inputs")
            or "/docs/inputs" in rel)


def block(reason: str) -> None:
    """Exit code 2: Claude Code blocks the action and shows stderr to Claude."""
    print(reason, file=sys.stderr)
    sys.exit(2)
