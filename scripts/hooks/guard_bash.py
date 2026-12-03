#!/usr/bin/env python3
"""PreToolUse(Bash) guard. Exit 2 (with a reason on stderr) blocks the command.

Blocks: git push; git add of docs/inputs, .private or review-archives (incl. -f); `git add -A` / `git add .` while
private paths are not git-ignored; rm -rf of / or the repo root (or a parent of it); any command that prints
.private/denylist.txt. Everything else is allowed.
"""
from __future__ import annotations

import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import PRIVATE_PROBES, block, project_root, read_event  # noqa: E402

SPLIT = re.compile(r"\|\||&&|;|\||\n|&(?!>)")
PRIV_WORDS = ("docs/inputs", ".private", "review-archives")
SAFE_DENYLIST_CMDS = {"ls", "test", "[", "stat"}


def segments(cmd: str):
    for seg in SPLIT.split(cmd):
        seg = seg.strip()
        if not seg:
            continue
        try:
            yield shlex.split(seg, comments=False)
        except ValueError:
            yield seg.split()


def git_sub(tokens: list[str]) -> tuple[str, list[str]] | None:
    """Return (subcommand, args after it) for a `git ...` token list, skipping global options."""
    i = 0
    while i < len(tokens) and "=" in tokens[i] and not tokens[i].startswith("-"):
        i += 1  # leading VAR=value
    if i >= len(tokens) or os.path.basename(tokens[i]) != "git":
        return None
    i += 1
    while i < len(tokens) and tokens[i].startswith("-"):
        i += 2 if tokens[i] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace") else 1
    return (tokens[i], tokens[i + 1:]) if i < len(tokens) else ("", [])


def private_not_ignored(root: Path) -> bool:
    """True if any private path is NOT covered by .gitignore (or git cannot tell: fail closed)."""
    for p in PRIVATE_PROBES:
        try:
            res = subprocess.run(["git", "-C", str(root), "check-ignore", "-q", p + "probe.md"], capture_output=True, timeout=10)
        except (OSError, subprocess.SubprocessError):
            return True
        if res.returncode != 0:
            return True
    return False


def is_dangerous_rm_target(target: str, root: Path, cwd: Path) -> bool:
    t = os.path.expandvars(os.path.expanduser(target))
    if t in ("/", "/*", "//"):
        return True
    if any(c in t for c in "*?["):
        t = t.rstrip("*?[]") or "/"
        if t.endswith("/") and len(t) > 1 and Path(t.rstrip("/")).resolve() != root:
            t = t.rstrip("/")
    try:
        p = (cwd / t).resolve()
    except OSError:
        return False
    return p == Path("/") or p == root or p in root.parents


def check(cmd: str, root: Path, cwd: Path) -> str | None:
    for tokens in segments(cmd):
        if not tokens:
            continue
        g = git_sub(tokens)
        if g:
            sub, args = g
            if sub == "push":
                return "git push is blocked: the orchestrator/owner pushes; agents never push."
            if sub == "add":
                if any(any(w in a for w in PRIV_WORDS) for a in args):
                    return "git add of docs/inputs, .private or review-archives is blocked (private material; D-008/D-013), even with -f."
                flags = [a for a in args if a.startswith("-")]
                paths = [a for a in args if not a.startswith("-")]
                broad = any(f in ("-A", "--all", "-a") or (f.startswith("-") and not f.startswith("--") and "A" in f) for f in flags) \
                    or any(p in (".", "./", "*", ":/") for p in paths)
                if broad and private_not_ignored(root):
                    return "git add -A / git add . is blocked because private paths are not all git-ignored; fix .gitignore or add explicit files."
        cmd0 = os.path.basename(tokens[0])
        if cmd0 == "rm":
            recursive = any(t.startswith("-") and not t.startswith("--") and ("r" in t or "R" in t) for t in tokens[1:]) \
                or "--recursive" in tokens
            if recursive:
                for t in tokens[1:]:
                    if not t.startswith("-") and is_dangerous_rm_target(t, root, cwd):
                        return f"rm -rf of '{t}' (filesystem root, repository root or a parent) is blocked."
    if "denylist.txt" in cmd:
        for tokens in segments(cmd):
            if "denylist.txt" in " ".join(tokens):
                first = os.path.basename(tokens[0]) if tokens else ""
                gs = git_sub(tokens)
                if first in SAFE_DENYLIST_CMDS or (gs and gs[0] == "check-ignore"):
                    continue
                return "Printing or copying .private/denylist.txt is blocked (its terms are private). Use `kb privacy-check` instead."
    return None


def main() -> int:
    ev = read_event()
    if ev.get("tool_name", "Bash") != "Bash":
        return 0
    cmd = (ev.get("tool_input") or {}).get("command") or ""
    cwd = Path(ev.get("cwd") or project_root())
    reason = check(cmd, project_root(), cwd)
    if reason:
        block(f"BLOCKED by guard_bash: {reason}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
