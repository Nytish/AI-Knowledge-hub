"""Reads the manifest and lesson folders into plain objects. No rendering here."""
from __future__ import annotations

import ast
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from kb.common import REPO_ROOT, iter_lessons, load_config, load_yaml, split_front_matter
from kb.status import INDEX as STATUS_INDEX

AVAILABLE_FROM = STATUS_INDEX["drafted"]  # lessons below this are "coming soon"; no file content is shown

STATUS_LABEL = {
    "proposed": "Planned",
    "brief_draft": "Planned",
    "brief_approved": "Planned (outline approved)",
    "drafted": "Draft",
    "checks_passed": "Draft, automated checks passed",
    "edu_review_passed": "Educational review passed",
    "qa_passed": "Technical QA passed; owner review pending",
    "owner_review_passed": "Owner review passed",
    "beta_completed": "Beta tested",
    "reviewed": "Educational review and technical QA passed; owner review pending",
    "published": "Published",
    "needs_changes": "Being revised",
}

# Standard-library modules that do not work in the browser runner (Pyodide, no network, no GUI, no threads/processes).
# Deliberately conservative: a module listed here switches the in-browser runner off for the lesson.
BROWSER_UNSUPPORTED = {
    "tkinter", "turtle", "turtledemo", "curses", "readline", "ssl", "sqlite3", "lzma", "multiprocessing",
    "socket", "urllib", "http", "ftplib", "smtplib", "poplib", "imaplib", "telnetlib", "socketserver",
    "xmlrpc", "webbrowser", "ensurepip", "idlelib", "venv", "subprocess",
}


class SitegenError(Exception):
    pass


def status_rank(status: str) -> int:
    return STATUS_INDEX["drafted"] if status == "needs_changes" else STATUS_INDEX[status]


@dataclass
class Exercise:
    id: str
    level: str
    title: str
    task_md: str
    starter: str
    check: str


@dataclass
class Lesson:
    id: str
    title: str
    module_id: str
    status: str
    path: str  # repo-relative folder
    dirname: str
    outcomes: list[str]
    prerequisites: list[str]
    recommended: list[str]
    difficulty: str | None
    duration_minutes: int | None
    available: bool
    objectives: list[str] = field(default_factory=list)
    objectives_source: str = ""  # "lesson" | "brief" | ""
    body: str = ""  # lesson.md without front matter
    front_matter: dict = field(default_factory=dict)
    has_notebook: bool = False
    stdlib_only: bool = False
    runner_reason: str = ""  # why the in-browser runner is (not) offered
    exercises: list[Exercise] = field(default_factory=list)

    @property
    def runner(self) -> bool:
        return self.available and self.stdlib_only and bool(self.exercises)


@dataclass
class Module:
    id: str
    order: int
    title: str
    summary: str
    path: str
    dirname: str
    status: str
    lessons: list[Lesson]
    outcomes: list[dict]


@dataclass
class Project:
    id: str
    module: str
    title: str
    tier: str
    prerequisites: list[str]
    status: str
    dirname: str  # projects/<PRJ-ID>
    brief_body: str | None = None
    brief_meta: dict = field(default_factory=dict)
    rubric: dict | None = None

    has_starter: bool = False
    has_solution: bool = False

    @property
    def available(self) -> bool:
        """Shown only once written AND reviewed (manifest status reviewed or published), never on a draft brief alone."""
        return self.brief_body is not None and self.status in PROJECT_SHOWN_STATUSES


# Project statuses at which the site shows the project (it has passed educational review + technical QA).
PROJECT_SHOWN_STATUSES = {"reviewed", "published"}


@dataclass
class Site:
    root: Path
    config: dict
    modules: list[Module]
    projects: list[Project]
    repository: str
    branch: str

    def lesson(self, lesson_id: str) -> Lesson:
        for m in self.modules:
            for l in m.lessons:
                if l.id == lesson_id:
                    return l
        raise KeyError(lesson_id)

    def module(self, module_id: str) -> Module:
        for m in self.modules:
            if m.id == module_id:
                return m
        raise KeyError(module_id)

    @property
    def lessons(self) -> list[Lesson]:
        return [l for m in self.modules for l in m.lessons]


# ---------------------------------------------------------------- notebooks

def colab_url(repository: str, branch: str, lesson_path: str) -> str:
    """Colab URL for a lesson notebook. The repository stays 'OWNER/...' until kb.yaml is configured."""
    return f"https://colab.research.google.com/github/{repository}/blob/{branch}/{lesson_path}/notebook.ipynb"


def repository_configured(repository: str) -> bool:
    return not repository.startswith("OWNER/")


def _cell_source(cell: dict) -> str:
    src = cell.get("source", "")
    return "".join(src) if isinstance(src, list) else src


_IMPORT_RE = re.compile(r"^\s*(?:import|from)\s+([A-Za-z_][A-Za-z0-9_]*)", re.M)


def notebook_imports(nb: dict) -> tuple[set[str], bool]:
    """Top-level imported module names in code cells, and whether shell/pip magics are used."""
    names: set[str] = set()
    magics = False
    for cell in nb.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        src = _cell_source(cell)
        lines = []
        for line in src.splitlines():
            if line.lstrip().startswith(("!", "%", "?")):
                magics = True
                continue
            lines.append(line)
        code = "\n".join(lines)
        try:
            tree = ast.parse(code)
        except SyntaxError:
            names.update(_IMPORT_RE.findall(code))
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names.update(a.name.split(".")[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom):
                names.add(node.module.split(".")[0] if node.module and node.level == 0 else "<relative>")
    return names, magics


def notebook_local_modules(nb: dict) -> set[str]:
    """Names of .py modules that the notebook itself creates (open("x.py", "w") / Path("x.py").write_text / %%writefile)."""
    import re as _re
    found: set[str] = set()
    for c in nb.get("cells", []):
        if c.get("cell_type") != "code":
            continue
        src = _cell_source(c)
        for m in _re.finditer(r"""["']([A-Za-z_][A-Za-z0-9_]*)\.py["']""", src):
            found.add(m.group(1))
        for m in _re.finditer(r"^%%writefile\s+([A-Za-z_][A-Za-z0-9_]*)\.py", src, _re.M):
            found.add(m.group(1))
    return found


def runner_decision(nb: dict | None, override: Any = None) -> tuple[bool, str]:
    """(stdlib_only, reason). `override` is an optional boolean `browser_runner` in the lesson brief."""
    if override is False:
        return False, "browser_runner: false in the lesson brief"
    if nb is None:
        return False, "no notebook"
    names, magics = notebook_imports(nb)
    if magics:
        return False, "notebook uses shell or pip magics"
    stdlib = set(sys.stdlib_module_names)
    local = notebook_local_modules(nb)  # modules the notebook writes itself (e.g. a lesson's own helper .py file)
    third = sorted(n for n in names if n not in stdlib and n not in local)
    if third:
        return False, "notebook imports non-standard-library modules: " + ", ".join(third)
    bad = sorted(n for n in names if n in BROWSER_UNSUPPORTED)
    if bad:
        return False, "notebook imports standard-library modules that do not work in the browser runner: " + ", ".join(bad)
    return True, "notebook imports only the Python standard library"


def exercises_from_notebook(nb: dict, exercises_yaml: dict | None) -> list[Exercise]:
    """Starter + check cells tagged kb:starter:<id> / kb:check:<id>, with the task text from the markdown cell before."""
    cells = nb.get("cells", [])
    starters: dict[str, int] = {}
    checks: dict[str, int] = {}
    for i, c in enumerate(cells):
        for t in c.get("metadata", {}).get("tags", []) or []:
            if t.startswith("kb:starter:"):
                starters[t.split(":", 2)[2]] = i
            elif t.startswith("kb:check:"):
                checks[t.split(":", 2)[2]] = i
    meta = {e["id"]: e for e in (exercises_yaml or {}).get("exercises", [])}
    order = [e["id"] for e in (exercises_yaml or {}).get("exercises", [])] or sorted(starters, key=starters.get)
    out = []
    for ex_id in order:
        if ex_id not in starters or ex_id not in checks:
            continue
        si = starters[ex_id]
        task_md = ""
        j = si - 1
        if j >= 0 and cells[j].get("cell_type") == "markdown":
            text = _cell_source(cells[j])
            parts = re.split(r"(?m)^(?=### )", text)
            task_md = parts[-1].strip()
            task_md = re.sub(r"\A###[^\n]*\n?", "", task_md).strip()
        info = meta.get(ex_id, {})
        out.append(Exercise(
            id=ex_id,
            level=info.get("level", ""),
            title=info.get("title", ex_id),
            task_md=task_md,
            starter=_cell_source(cells[si]).rstrip("\n") + "\n",
            check=_cell_source(cells[checks[ex_id]]).rstrip("\n") + "\n",
        ))
    return out


# ---------------------------------------------------------------- loading

def _lesson(root: Path, module: dict, raw: dict) -> Lesson:
    folder = root / raw["path"]
    available = status_rank(raw["status"]) >= AVAILABLE_FROM
    lesson = Lesson(
        id=raw["id"], title=raw["title"], module_id=module["id"], status=raw["status"], path=raw["path"],
        dirname=Path(raw["path"]).name, outcomes=list(raw.get("outcomes") or []),
        prerequisites=list(raw.get("prerequisites") or []), recommended=list(raw.get("recommended") or []),
        difficulty=raw.get("difficulty"), duration_minutes=raw.get("duration_minutes"), available=available,
    )
    brief_path = folder / "brief.md"
    brief_fm: dict = {}
    if brief_path.exists():
        brief_fm = split_front_matter(brief_path.read_text(encoding="utf-8"))[0] or {}
    if available:
        lesson_path = folder / "lesson.md"
        if not lesson_path.exists():
            raise SitegenError(f"{raw['id']} has status {raw['status']} but {lesson_path} is missing")
        fm, body = split_front_matter(lesson_path.read_text(encoding="utf-8"))
        if fm is None:
            raise SitegenError(f"{lesson_path}: missing or invalid front matter")
        lesson.front_matter, lesson.body = fm, body
        lesson.objectives = [str(o) for o in fm.get("objectives") or []]
        lesson.objectives_source = "lesson" if lesson.objectives else ""
        lesson.difficulty = fm.get("difficulty", lesson.difficulty)
        lesson.duration_minutes = fm.get("duration_minutes", lesson.duration_minutes)
        nb_path = folder / fm.get("notebook", "notebook.ipynb")
        nb = json.loads(nb_path.read_text(encoding="utf-8")) if nb_path.exists() else None
        lesson.has_notebook = nb is not None
        stdlib, reason = runner_decision(nb, brief_fm.get("browser_runner"))
        lesson.stdlib_only = stdlib
        lesson.runner_reason = reason
        ex_path = folder / "exercises.yaml"
        if nb is not None and stdlib:
            lesson.exercises = exercises_from_notebook(nb, load_yaml(ex_path) if ex_path.exists() else None)
            if not lesson.exercises:
                lesson.runner_reason = "no tagged starter/check cells in the notebook"
    else:
        lesson.objectives = [str(o) for o in brief_fm.get("objectives") or []]
        lesson.objectives_source = "brief" if lesson.objectives else ""
        if brief_fm.get("duration_minutes") and not lesson.duration_minutes:
            lesson.duration_minutes = brief_fm["duration_minutes"]
    return lesson


def _projects(root: Path, manifest: dict) -> list[Project]:
    out = []
    for raw in manifest.get("projects") or []:
        p = Project(id=raw["id"], module=raw["module"], title=raw["title"], tier=raw.get("tier", ""),
                    prerequisites=list(raw.get("prerequisites") or []), status=raw.get("status", "proposed"),
                    dirname=raw["id"].lower())
        folder = root / "projects" / raw["id"]
        brief = folder / "brief.md"
        if brief.exists():
            fm, body = split_front_matter(brief.read_text(encoding="utf-8"))
            p.brief_meta, p.brief_body = fm or {}, body
            p.has_starter = (folder / "starter.ipynb").exists()
            p.has_solution = (folder / "reference-solution.ipynb").exists()
            rubric = folder / "rubric.yaml"
            if rubric.exists():
                p.rubric = yaml.safe_load(rubric.read_text(encoding="utf-8"))
        out.append(p)
    return out


def load_site(root: Path | None = None) -> Site:
    root = Path(root or REPO_ROOT)
    manifest = load_yaml(root / "curriculum" / "manifest.yaml")
    cfg = load_config(root)
    outcomes_by_module: dict[str, list[dict]] = {}
    for o in manifest.get("outcomes") or []:
        outcomes_by_module.setdefault(o["module"], []).append(o)
    modules = []
    for m in sorted(manifest["modules"], key=lambda x: x["order"]):
        modules.append(Module(
            id=m["id"], order=m["order"], title=m["title"], summary=m.get("summary", ""), path=m["path"],
            dirname=Path(m["path"]).name, status=m.get("status", "proposed"),
            lessons=[_lesson(root, m, l) for l in m.get("lessons") or []],
            outcomes=outcomes_by_module.get(m["id"], []),
        ))
    return Site(root=root, config=cfg, modules=modules, projects=_projects(root, manifest),
                repository=cfg.get("repository", "OWNER/free-ai-ml-knowledge-base"),
                branch=cfg.get("default_branch", "main"))
