"""Command-line entry point:  PYTHONPATH=tools python -m kb <command>   (see `--help`)."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import yaml

from . import curriculum, lessons, notebooks, resources, security, status
from .common import REPO_ROOT, Report, iter_lessons, load_config, load_yaml, schema_issues
from .status import at_least

TEMPLATES = {
    "brief": "templates/lesson-brief.md",
    "lesson": "templates/lesson.md",
    "notebook": "templates/notebook.ipynb",
    "quiz": "templates/quiz.yaml",
    "exercises": "templates/exercises.yaml",
    "rubric": "templates/project-rubric.yaml",
}


class InputError(Exception):
    """Malformed input reported as a clear one-line message (no traceback)."""


MANIFEST_REQUIRED = ("schema_version", "project", "benchmark", "lesson_rules", "modules", "projects", "outcomes")


def _manifest(root: Path) -> dict:
    m = load_yaml(root / "curriculum" / "manifest.yaml")
    if not isinstance(m, dict):
        raise TypeError("curriculum/manifest.yaml is empty or not a mapping")
    for key in MANIFEST_REQUIRED:
        if key not in m:
            raise InputError(f"manifest missing required key '{key}'")
    return m


def _catalogue(root: Path) -> dict | None:
    p = root / "resources" / "catalogue.yaml"
    return load_yaml(p) if p.exists() else None


def _lesson(manifest: dict, lesson_id: str) -> dict:
    for _, l in iter_lessons(manifest):
        if l["id"] == lesson_id:
            return l
    raise SystemExit(f"unknown lesson id {lesson_id}")


def cmd_curriculum(root: Path) -> Report:
    return curriculum.validate_manifest(_manifest(root), root, _catalogue(root))


def cmd_resources(root: Path, check_urls: bool = False) -> Report:
    cat = _catalogue(root)
    if cat is None:
        r = Report("resource catalogue")
        r.error("missing-file", "resources/catalogue.yaml", "catalogue not found")
        return r
    r = resources.validate_catalogue(cat, _manifest(root))
    if check_urls:
        r.extend(resources.check_links(cat))
    return r


def cmd_templates(root: Path) -> Report:
    r = Report("templates")
    t = {k: root / v for k, v in TEMPLATES.items()}
    for k, p in t.items():
        if not p.exists():
            r.error("missing-file", str(p), "template missing")
    if r.errors:
        return r
    r.extend(lessons.validate_brief(t["brief"], template=True))
    r.extend(lessons.validate_lesson_md(t["lesson"], template=True))
    r.extend(lessons.validate_quiz(t["quiz"], template=True))
    r.extend(lessons.validate_exercises(t["exercises"], template=True))
    r.extend(notebooks.validate_notebook(t["notebook"], root, template=True))
    schema_issues("rubric", load_yaml(t["rubric"]), str(t["rubric"]), r)
    return r


def cmd_config(root: Path) -> Report:
    r = Report("configuration")
    if "OWNER" in str(load_config(root).get("repository", "")):
        r.warn("placeholder-config", "kb.yaml", "repository contains OWNER placeholder; "
               "Colab badge repository check disabled until the repository exists")
    return r


def cmd_content(root: Path, only: list[str] | None = None) -> Report:
    """Validate every lesson directory whose status says files should exist."""
    r = Report("lesson content")
    manifest, cat, cfg = _manifest(root), _catalogue(root), load_config(root)
    n = 0
    for _, l in iter_lessons(manifest):
        if only and l["id"] not in only:
            continue
        d = root / l["path"]
        if at_least(l["status"], "brief_draft") or (d / "brief.md").exists():
            r.extend(lessons.validate_brief(d / "brief.md", l, cat))
            n += 1
        # validate lesson files whenever they exist, whatever the status (a gate run before the status
        # update must still check lesson.md -- bug found 2026-11-30)
        if (at_least(l["status"], "drafted") and l["status"] != "brief_draft") or (d / "lesson.md").exists():
            for name, fn in (("lesson.md", lambda p: lessons.validate_lesson_md(p, l, cat)),
                             ("quiz.yaml", lambda p: lessons.validate_quiz(p, l["id"])),
                             ("exercises.yaml", lambda p: lessons.validate_exercises(p, l["id"])),
                             ("notebook.ipynb", lambda p: notebooks.validate_notebook(p, root, l["id"], config=cfg))):
                if (d / name).exists():
                    r.extend(fn(d / name))
    r.stats = {"lesson_dirs_checked": n}
    return r


def cmd_transitions(root: Path, base: str, strict: bool = False) -> Report:
    r = Report(f"status transitions vs {base}")
    try:
        old_text = subprocess.run(["git", "-C", str(root), "show", f"{base}:curriculum/manifest.yaml"],
                                  capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        (r.error if strict else r.info)("no-base", base, "base manifest not found; transition check skipped")
        return r
    status.compare_manifests(yaml.safe_load(old_text), _manifest(root), r)
    return r


def cmd_run_lessons(root: Path, base: str, run_all: bool) -> list[Report]:
    """Execute lesson notebooks and exercise tests: all lessons, or only those touched since `base` (D-009)."""
    from .changed import changed_files, plan

    manifest, cfg = _manifest(root), load_config(root)
    timeout = cfg.get("notebook_timeout_seconds", 300)
    if not run_all:
        p = plan(changed_files(root, base), manifest)
        run_all = p["execute_all_notebooks"]
        wanted = set(p["lessons"])
    out: list[Report] = []
    for _, l in iter_lessons(manifest):
        d = root / l["path"]
        if not (d / "notebook.ipynb").exists() or (not run_all and l["id"] not in wanted):
            continue
        out.append(notebooks.run_notebook(d / "notebook.ipynb", timeout))
        if (d / "exercises.yaml").exists():
            out.append(notebooks.test_exercises(d, timeout))
    if not out:
        r = Report("run lessons")
        r.info("nothing-to-run", "all" if run_all else base, "no lesson notebooks to run")
        out.append(r)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="kb", description="Free AI/ML Knowledge Base content-engine tools")
    ap.add_argument("--root", type=Path, default=REPO_ROOT)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate-curriculum", help="IDs, references, outcomes, prerequisites, paths, status evidence")
    p = sub.add_parser("validate-resources", help="resource catalogue rules")
    p.add_argument("--check-urls", action="store_true", help="also fetch every URL (network)")
    sub.add_parser("validate-templates", help="structure of templates/")
    p = sub.add_parser("validate-lessons", help="briefs/lessons/quizzes/exercises/notebooks (static)")
    p.add_argument("lessons", nargs="*", help="lesson ids (default: all with files)")
    p = sub.add_parser("validate-notebooks", help="static checks; --execute runs them in a fresh kernel")
    p.add_argument("paths", nargs="*", type=Path)
    p.add_argument("--execute", action="store_true")
    p = sub.add_parser("test-exercises", help="starter must fail its check; reference solution must pass")
    p.add_argument("lessons", nargs="+")
    p = sub.add_parser("scan-secrets", help="credential patterns in public files")
    p.add_argument("paths", nargs="*", type=Path)
    sub.add_parser("privacy-check", help="private files untracked/ignored; no personal terms or e-mails")
    p = sub.add_parser("check-transitions", help="lesson status changes vs a git ref are legal")
    p.add_argument("--base", default="origin/main")
    p.add_argument("--strict", action="store_true", help="fail if the base manifest cannot be read (use in CI)")
    sub.add_parser("status-report", help="markdown table of lesson statuses")
    p = sub.add_parser("hash-lesson", help="content hash to record at owner review")
    p.add_argument("lesson")
    p = sub.add_parser("changed", help="JSON plan of checks for files changed since --base")
    p.add_argument("--base", default="origin/main")
    p = sub.add_parser("run-lessons", help="execute notebooks + test exercises for changed lessons (or --all)")
    p.add_argument("--base", default="origin/main")
    p.add_argument("--all", action="store_true")
    sub.add_parser("validate-all", help="everything except notebook execution and URL checks")
    a = ap.parse_args(argv)
    try:
        return _dispatch(a)
    except InputError as exc:
        print(f"ERROR   input-error {exc}")
        print("OVERALL: FAIL")
        return 1
    except (yaml.YAMLError, OSError, KeyError, TypeError, AttributeError) as exc:
        # malformed input: report clearly instead of a traceback (fail closed)
        print(f"ERROR   input-error {type(exc).__name__}: {str(exc)[:300]}")
        print("OVERALL: FAIL")
        return 1


def _dispatch(a) -> int:
    root = a.root.resolve()

    reports: list[Report] = []
    if a.cmd == "validate-curriculum":
        reports.append(cmd_curriculum(root))
    elif a.cmd == "validate-resources":
        reports.append(cmd_resources(root, a.check_urls))
    elif a.cmd == "validate-templates":
        reports.append(cmd_templates(root))
    elif a.cmd == "validate-lessons":
        reports.append(cmd_content(root, a.lessons or None))
    elif a.cmd == "validate-notebooks":
        paths = a.paths or sorted((root / "content").rglob("notebook.ipynb"))
        cfg = load_config(root)
        for p in paths:
            reports.append(notebooks.validate_notebook(p, root, config=cfg))
            if a.execute:
                reports.append(notebooks.run_notebook(p, cfg.get("notebook_timeout_seconds", 300)))
        if not paths:
            print("no notebooks found")
    elif a.cmd == "test-exercises":
        m = _manifest(root)
        cfg = load_config(root)
        for lid in a.lessons:
            reports.append(notebooks.test_exercises(root / _lesson(m, lid)["path"], cfg.get("notebook_timeout_seconds", 300)))
    elif a.cmd == "scan-secrets":
        reports.append(security.scan_secrets(root, [p.resolve() for p in a.paths] or None))
    elif a.cmd == "privacy-check":
        reports.append(security.privacy_check(root))
    elif a.cmd == "check-transitions":
        reports.append(cmd_transitions(root, a.base, a.strict))
    elif a.cmd == "status-report":
        print(status.status_table(_manifest(root)))
        return 0
    elif a.cmd == "hash-lesson":
        print(status.lesson_hash(root / _lesson(_manifest(root), a.lesson)["path"]))
        return 0
    elif a.cmd == "changed":
        from .changed import changed_files, plan
        print(json.dumps(plan(changed_files(root, a.base), _manifest(root)), indent=2))
        return 0
    elif a.cmd == "run-lessons":
        reports += cmd_run_lessons(root, a.base, a.all)
    elif a.cmd == "validate-all":
        reports += [cmd_curriculum(root), cmd_resources(root), cmd_templates(root), cmd_content(root),
                    security.scan_secrets(root), security.privacy_check(root), cmd_config(root)]
    failed = False
    for r in reports:
        print(r.render())
        print()
        failed |= not r.ok
    print("OVERALL:", "FAIL" if failed else "PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
