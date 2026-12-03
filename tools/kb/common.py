"""Shared helpers: repository paths, YAML/front-matter loading, schema validation and issue reporting."""
from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable

import yaml

REPO_ROOT = Path(os.environ.get("KB_ROOT", Path(__file__).resolve().parents[2]))
SCHEMA_DIR = Path(__file__).resolve().parents[2] / "schemas"

LESSON_FILES = ("lesson.md", "notebook.ipynb", "quiz.yaml", "exercises.yaml")


@dataclass
class Issue:
    level: str  # "error" | "warning" | "info"
    code: str
    where: str
    message: str

    def __str__(self) -> str:
        return f"{self.level.upper():7} {self.code:28} {self.where}: {self.message}"


@dataclass
class Report:
    title: str = ""
    issues: list[Issue] = field(default_factory=list)
    stats: dict[str, Any] = field(default_factory=dict)

    def error(self, code: str, where: str, message: str) -> None:
        self.issues.append(Issue("error", code, where, message))

    def warn(self, code: str, where: str, message: str) -> None:
        self.issues.append(Issue("warning", code, where, message))

    def info(self, code: str, where: str, message: str) -> None:
        self.issues.append(Issue("info", code, where, message))

    def extend(self, other: "Report") -> None:
        self.issues.extend(other.issues)
        self.stats.update({k: v for k, v in other.stats.items() if k not in self.stats})

    @property
    def errors(self) -> list[Issue]:
        return [i for i in self.issues if i.level == "error"]

    @property
    def warnings(self) -> list[Issue]:
        return [i for i in self.issues if i.level == "warning"]

    @property
    def ok(self) -> bool:
        return not self.errors

    def codes(self, level: str | None = None) -> set[str]:
        return {i.code for i in self.issues if level is None or i.level == level}

    def render(self) -> str:
        lines = [f"== {self.title} ==" if self.title else ""]
        for i in self.issues:
            lines.append(str(i))
        if self.stats:
            lines.append("stats: " + json.dumps(self.stats, sort_keys=True))
        lines.append(f"result: {'PASS' if self.ok else 'FAIL'} ({len(self.errors)} errors, {len(self.warnings)} warnings)")
        return "\n".join(l for l in lines if l)


def load_yaml(path: Path) -> Any:
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


def split_front_matter(text: str) -> tuple[dict | None, str]:
    m = FRONT_MATTER_RE.match(text)
    if not m:
        return None, text
    try:
        data = yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        return None, text[m.end():]
    return (data if isinstance(data, dict) else None), text[m.end():]


def front_matter_error(text: str) -> str | None:
    """YAML parser error for the front matter as 'line N, column M: problem', or None if it parses/absent."""
    m = FRONT_MATTER_RE.match(text)
    if not m:
        return None
    try:
        yaml.safe_load(m.group(1))
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        problem = getattr(exc, "problem", None) or str(exc)
        loc = f"line {mark.line + 2}, column {mark.column + 1}: " if mark else ""  # +1 for the '---' line
        return (loc + str(problem))[:200]
    return None


@lru_cache(maxsize=None)
def _validator(name: str):
    import jsonschema
    import referencing

    common = json.loads((SCHEMA_DIR / "_common.schema.json").read_text(encoding="utf-8"))
    schema = json.loads((SCHEMA_DIR / f"{name}.schema.json").read_text(encoding="utf-8"))
    registry = referencing.Registry().with_resource("kb:common", referencing.Resource.from_contents(common))
    return jsonschema.Draft202012Validator(schema, registry=registry)


def schema_issues(name: str, data: Any, where: str, report: Report) -> None:
    """Validate `data` against schemas/<name>.schema.json and add one error per violation."""
    for err in sorted(_validator(name).iter_errors(data), key=lambda e: list(e.absolute_path)):
        path = "/".join(str(p) for p in err.absolute_path) or "(root)"
        report.error("schema", f"{where}#{path}", err.message[:300])


def load_config(root: Path = REPO_ROOT) -> dict:
    cfg = root / "kb.yaml"
    return load_yaml(cfg) if cfg.exists() else {}


def iter_lessons(manifest: dict) -> Iterable[tuple[dict, dict]]:
    for module in manifest.get("modules", []) or []:
        for lesson in module.get("lessons", []) or []:
            yield module, lesson


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(path)
