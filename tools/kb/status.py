"""Lesson lifecycle: ordered statuses, evidence required for each, legal transitions and content hashing."""
from __future__ import annotations

import hashlib
from pathlib import Path

from .common import LESSON_FILES, Report

ORDER = [
    "proposed",
    "brief_draft",
    "brief_approved",
    "drafted",
    "checks_passed",
    "edu_review_passed",
    "qa_passed",
    "owner_review_passed",
    "beta_completed",
    "published",
]
NEEDS_CHANGES = "needs_changes"
INDEX = {s: i for i, s in enumerate(ORDER)}


def rank(status: str) -> int:
    """Position in the lifecycle; needs_changes ranks like 'drafted' (content exists, approvals void)."""
    return INDEX["drafted"] if status == NEEDS_CHANGES else INDEX[status]


def at_least(status: str, target: str) -> bool:
    if status == NEEDS_CHANGES:
        return INDEX[target] <= INDEX["drafted"]
    return INDEX[status] >= INDEX[target]


def lesson_hash(lesson_dir: Path) -> str:
    """SHA-256 over every learner-facing file in the lesson folder (relative path + bytes, sorted).

    brief.md is excluded: it is approved separately. Diagrams and data files are included, so editing them
    after owner review invalidates the approval."""
    h = hashlib.sha256()
    files = sorted(p for p in lesson_dir.rglob("*") if p.is_file() and p.name != "brief.md"
                   and "__pycache__" not in p.parts and ".ipynb_checkpoints" not in p.parts)
    for name in LESSON_FILES:
        if not (lesson_dir / name).exists():
            h.update(f"<missing {name}>".encode())
    for p in files:
        h.update(str(p.relative_to(lesson_dir)).encode())
        h.update(b"\0")
        h.update(p.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def evidence_issues(lesson: dict, root: Path, rules: dict, report: Report) -> None:
    """Check that the evidence recorded for a lesson supports its status."""
    lid, status = lesson["id"], lesson["status"]
    ev = lesson.get("evidence") or {}
    author = (lesson.get("authoring") or {}).get("drafted_by")
    nb_author = (lesson.get("authoring") or {}).get("notebook_by")
    ldir = root / lesson["path"]

    if not at_least(status, "drafted"):
        early = [n for n in LESSON_FILES if (ldir / n).exists()]
        if early:
            report.error("premature-content", lid,
                         f"lesson files {early} exist but status is {status}; draft only after the brief is approved")
    if status == "proposed" and (ldir / "brief.md").exists():
        report.error("premature-content", lid, "brief.md exists but status is proposed; set status to brief_draft")
    if status == NEEDS_CHANGES and not ev.get("changes_requested"):
        report.error("evidence-missing", lid, "needs_changes requires evidence.changes_requested")
    if at_least(status, "brief_draft"):
        if lesson.get("difficulty") is None or lesson.get("duration_minutes") is None:
            report.error("lesson-metadata", lid, f"status {status} requires difficulty and duration_minutes")
        if not (ldir / "brief.md").exists():
            report.error("missing-file", lid, f"status {status} requires {lesson['path']}/brief.md")
    if at_least(status, "brief_approved") and not ev.get("brief"):
        report.error("evidence-missing", lid, "brief approval (evidence.brief) not recorded")
    if at_least(status, "drafted"):
        if not author:
            report.error("evidence-missing", lid, "authoring.drafted_by not recorded")
        for name in LESSON_FILES:
            if not (ldir / name).exists():
                report.error("missing-file", lid, f"status {status} requires {lesson['path']}/{name}")
        n = len(lesson.get("resources") or [])
        lo, hi = rules["resources"]["min"], rules["resources"]["max"]
        if not lo <= n <= hi:
            report.error("resource-count", lid, f"{n} resources linked; lessons need {lo}-{hi}")
    if status == NEEDS_CHANGES:
        return
    if at_least(status, "checks_passed"):
        ac = ev.get("automated_checks") or {}
        if ac.get("result") != "pass":
            report.error("evidence-missing", lid, "automated checks not recorded as pass")
    for target, key in (("edu_review_passed", "educational_review"), ("qa_passed", "technical_qa")):
        if at_least(status, target):
            rv = ev.get(key) or {}
            if rv.get("result") != "pass":
                report.error("evidence-missing", lid, f"{key} not recorded as pass")
            elif rv.get("reviewer") in {author, nb_author}:
                report.error("self-review", lid, f"{key} reviewer must differ from the author ({rv.get('reviewer')})")
    if at_least(status, "owner_review_passed"):
        orv = ev.get("owner_review") or {}
        if not orv:
            report.error("evidence-missing", lid, "owner review not recorded")
        elif orv.get("by") != "project-owner":
            report.error("owner-identity", lid, "owner_review.by must be 'project-owner' (only the Project Owner approves)")
        elif ldir.exists() and orv.get("content_sha256") != lesson_hash(ldir):
            report.error("stale-approval", lid,
                         "lesson files changed after owner review (content hash mismatch); re-review or reset status")
    if at_least(status, "beta_completed"):
        need = rules.get("beta_completions_required", 1)
        if (ev.get("beta") or {}).get("completed_count", 0) < need:
            report.error("evidence-missing", lid, f"beta completions below required {need}")
    if at_least(status, "published"):
        if not ev.get("release"):
            report.error("evidence-missing", lid, "release approval not recorded")
        elif ev["release"].get("approved_by") != "project-owner":
            report.error("owner-identity", lid, "release.approved_by must be 'project-owner'")
    if at_least(status, "brief_approved") and ev.get("brief") and ev["brief"].get("approved_by") != "project-owner":
        report.error("owner-identity", lid, "brief.approved_by must be 'project-owner'")


def check_transition(old: str, new: str) -> str | None:
    """Return an error message if moving a lesson from `old` to `new` in one change is not allowed.

    Allowed: no change; one step forward; any step backwards (e.g. reset after edits);
    entering needs_changes from drafted or later; leaving needs_changes back to drafted.
    """
    if old == new:
        return None
    if new == NEEDS_CHANGES:
        return None if at_least(old, "drafted") else f"cannot request changes before drafting ({old})"
    if old == NEEDS_CHANGES:
        return None if new in ("drafted", "proposed", "brief_draft", "brief_approved") else \
            f"needs_changes must return to drafted first, not {new}"
    if INDEX[new] < INDEX[old]:
        return None
    if INDEX[new] == INDEX[old] + 1:
        return None
    return f"skips lifecycle steps ({old} -> {new}); advance one step at a time"


def compare_manifests(old: dict, new: dict, report: Report) -> None:
    from .common import iter_lessons

    before = {l["id"]: l["status"] for _, l in iter_lessons(old)}
    for _, lesson in iter_lessons(new):
        prev = before.get(lesson["id"])
        if prev is None:
            if lesson["status"] not in ("proposed", "brief_draft"):
                report.error("illegal-transition", lesson["id"], f"new lesson must start as proposed/brief_draft, not {lesson['status']}")
            continue
        msg = check_transition(prev, lesson["status"])
        if msg:
            report.error("illegal-transition", lesson["id"], msg)


def status_table(manifest: dict) -> str:
    from collections import Counter

    from .common import iter_lessons

    rows = ["| Lesson | Title | Status |", "|---|---|---|"]
    counts: Counter = Counter()
    for _, l in iter_lessons(manifest):
        counts[l["status"]] += 1
        if l["status"] != "proposed":
            rows.append(f"| {l['id']} | {l['title']} | {l['status']} |")
    summary = ", ".join(f"{s}: {counts[s]}" for s in ORDER + [NEEDS_CHANGES] if counts[s])
    return f"Lesson status summary -- {summary}\n\n" + "\n".join(rows)
