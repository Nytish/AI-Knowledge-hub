"""Secret scanning and privacy guard (keeps private source material and personal data out of public files)."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

from .common import Report

# Patterns for common credential formats. Kept specific to avoid noise in teaching material.
SECRET_PATTERNS: list[tuple[str, re.Pattern]] = [
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("anthropic-key", re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{20,}")),
    ("openai-style-key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    ("github-token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,})")),
    ("huggingface-token", re.compile(r"\bhf_[A-Za-z0-9]{30,}\b")),
    ("groq-key", re.compile(r"\bgsk_[A-Za-z0-9]{40,}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("private-key-block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----")),
    ("hardcoded-credential", re.compile(
        r"(?i)\b(?:api[_-]?key|secret|token|password|passwd)\b\s*[:=]\s*['\"](?!your|<|\{|xxx|example|placeholder|dummy|test)"
        r"[A-Za-z0-9_\-/+=]{16,}['\"]")),
]
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
EMAIL_ALLOW = re.compile(r"(?i)@(?:example\.(?:com|org|net)|users\.noreply\.github\.com)$|^noreply@|^git@github\.com$")
PRIVATE_PATHS = ("docs/inputs/", "review-archives/", ".private/")
PRIVATE_DIR_NAMES = {".private", "review-archives"}


def is_private_path(rel: str) -> bool:
    """True for private material at any depth: a `.private`/`review-archives` component, or a `docs/inputs/` dir."""
    rel = rel.replace("\\", "/")
    parts = rel.split("/")
    if set(parts[:-1]) & PRIVATE_DIR_NAMES or parts[-1] in PRIVATE_DIR_NAMES:
        return True
    return rel.startswith("docs/inputs/") or "/docs/inputs/" in rel
TEXT_SUFFIXES = {".md", ".py", ".yaml", ".yml", ".json", ".ipynb", ".txt", ".toml", ".cfg", ".ini", ".sh", ".html",
                 ".css", ".js", ".csv", ".svg", ".xml", ""}
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", "node_modules"}


def _third_party_licence(relp: str) -> bool:
    """Third-party licence texts must keep their authors' copyright lines (which may contain e-mail addresses)."""
    name = relp.rsplit("/", 1)[-1].upper()
    third_party_dir = any(p in relp for p in ("/vendor/", "THIRD_PARTY_LICENSES/"))
    return third_party_dir and ("LICENSE" in name or "LICENCE" in name or "COPYING" in name or "NOTICE" in name)


def scan_text(text: str, where: str, report: Report) -> None:
    for n, line in enumerate(text.splitlines(), start=1):
        for name, pat in SECRET_PATTERNS:
            if pat.search(line):
                report.error("secret", f"{where}:{n}", f"possible {name} (value not shown)")


def git_files(root: Path, include_untracked: bool = True) -> list[Path] | None:
    """Files that are (or would be) part of the public repository: tracked + staged + untracked-but-not-ignored."""
    args = ["git", "-C", str(root), "ls-files", "-z", "--cached"]
    if include_untracked:
        args += ["--others", "--exclude-standard"]
    try:
        out = subprocess.run(args, capture_output=True, check=True).stdout.decode()
    except (OSError, subprocess.CalledProcessError):
        return None
    return sorted({root / p for p in out.split("\0") if p})


def candidate_files(root: Path, paths: list[Path] | None = None) -> list[Path]:
    if paths:
        files: list[Path] = []
        for p in paths:
            files += [f for f in p.rglob("*") if f.is_file()] if p.is_dir() else [p]
    else:
        files = git_files(root) or [f for f in root.rglob("*") if f.is_file()]
    return [f for f in files if f.exists() and not (set(f.relative_to(root).parts) & SKIP_DIRS if f.is_relative_to(root) else False)
            and f.suffix.lower() in TEXT_SUFFIXES]


def scan_secrets(root: Path, paths: list[Path] | None = None) -> Report:
    r = Report("secret scan")
    files = candidate_files(root, paths)
    for f in files:
        try:
            text = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        scan_text(text, str(f.relative_to(root)) if f.is_relative_to(root) else str(f), r)
    r.stats = {"files_scanned": len(files)}
    return r


def privacy_check(root: Path) -> Report:
    """Guard the public tree: private paths untracked + ignored, no personal e-mail addresses,
    and no term from the local, untracked denylist (.private/denylist.txt)."""
    r = Report("privacy check")
    tracked = git_files(root, include_untracked=False)
    if tracked is None:
        r.warn("no-git", str(root), "not a git repository; tracked-file checks skipped")
        tracked = []
    for p in PRIVATE_PATHS:
        probe = root / p / "probe.md"
        res = subprocess.run(["git", "-C", str(root), "check-ignore", "-q", str(probe)], capture_output=True)
        if res.returncode != 0 and tracked:
            r.error("private-not-ignored", p, "private path is not covered by .gitignore")
    for f in tracked:
        if is_private_path(str(f.relative_to(root))):
            r.error("private-tracked", str(f.relative_to(root)), "private file is tracked or staged; run: git rm --cached <file>")
    public = [f for f in candidate_files(root) if not is_private_path(str(f.relative_to(root)))]
    deny_file = root / ".private" / "denylist.txt"
    terms: list[str] = []
    if deny_file.exists():
        terms = [t.strip() for t in deny_file.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]
    else:
        r.warn("no-denylist", ".private/denylist.txt", "local denylist missing; personal-term check skipped")
    term_res = [(i, re.compile(r"(?i)(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])")) for i, t in enumerate(terms, 1)]
    for f in public:
        try:
            text = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        relp = str(f.relative_to(root))
        for n, line in enumerate(text.splitlines(), start=1):
            for i, pat in term_res:
                if pat.search(line):
                    # never echo the term itself: CI logs may be public
                    r.error("private-term", f"{relp}:{n}", f"denylisted private term #{i} found")
            for m in EMAIL_RE.finditer(line):
                if _third_party_licence(relp):
                    continue  # attribution required by the third-party licence itself (D-056)
                if not EMAIL_ALLOW.search(m.group(0)):
                    r.error("email-address", f"{relp}:{n}", "e-mail address in a public file (use a role or GitHub handle)")
    r.stats = {"public_files_checked": len(public), "denylist_terms": len(terms)}
    return r
