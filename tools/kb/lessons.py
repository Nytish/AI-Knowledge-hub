"""Validation of lesson briefs, lesson Markdown, quizzes and exercise definitions."""
from __future__ import annotations

import os
import re
from pathlib import Path

from .common import Report, front_matter_error, load_yaml, schema_issues, split_front_matter
from .resources import fully_verified

BRIEF_SECTIONS = [
    "Summary",
    "Learner profile and prerequisites",
    "Learning objectives",
    "Context examples",
    "Teaching sequence",
    "Common misconceptions",
    "Exercise plan",
    "Quiz plan",
    "Notebook plan",
    "Resources and licences",
    "Accessibility and low-bandwidth",
    "Risks and open questions",
    "Owner approval",
]
LESSON_SECTIONS = [
    "Learning goals",
    "Why it matters",
    "Intuition first",
    "Worked example",
    "Exercises",
    "Common mistakes",
    "Self-check quiz",
    "Go deeper",
]
OPTIONAL_LESSON_SECTIONS = ["How to follow this lesson", "Video"]  # access levels (D-034); video only if needed
EXERCISE_LEVELS = ["Warm-up", "Practice", "Challenge"]
PLACEHOLDER_RE = re.compile(r"\{\{|\bTODO\b|\bTBD\b|lorem ipsum", re.I)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\((https?://[^)\s]+)\)")
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")


def _norm(title: str) -> str:
    return re.sub(r"^\d+[.)]\s*", "", title).strip()


def headings(body: str) -> list[tuple[int, str, int]]:
    out, fence = [], False
    for n, line in enumerate(body.splitlines(), start=1):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        m = HEADING_RE.match(line)
        if m and not fence:
            out.append((len(m.group(1)), _norm(m.group(2)), n))
    return out


def section_text(body: str, title: str) -> str:
    """Text under the level-2 heading `title`, up to the next level-2 heading."""
    lines, grab, fence = [], False, False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
        m = None if fence else HEADING_RE.match(line)
        if m and len(m.group(1)) == 2:
            grab = _norm(m.group(2)) == title
            continue
        if grab:
            lines.append(line)
    return "\n".join(lines)


def _check_sections(body: str, required: list[str], where: str, r: Report, optional: list[str] = ()) -> None:
    h2 = [t for lvl, t, _ in headings(body) if lvl == 2]
    missing = [s for s in required if s not in h2]
    for s in missing:
        r.error("missing-section", where, f"required section '## {s}' not found")
    present = [t for t in h2 if t in required]
    if not missing and present != required:
        r.error("section-order", where, f"sections out of order: {present}")
    for t in h2:
        if t not in required and t not in optional:
            r.warn("extra-section", where, f"unexpected level-2 section '## {t}'")


def _check_heading_levels(body: str, where: str, r: Report) -> None:
    prev = 1
    h1 = 0
    for lvl, t, line in headings(body):
        if lvl == 1:
            h1 += 1
        if lvl > prev + 1:
            r.error("heading-skip", f"{where}:{line}", f"heading level jumps from {prev} to {lvl} ('{t}')")
        prev = lvl
    if h1 != 1:
        r.error("h1-count", where, f"expected exactly one '# ' title heading, found {h1}")


def _check_images(body: str, where: str, r: Report, base: Path | None = None) -> None:
    body = "\n".join(INLINE_CODE_RE.sub("", line) for _, line in _outside_code(body))
    for m in IMAGE_RE.finditer(body):
        alt = m.group(1).strip()
        target = m.group(2).split()[0]
        if base is not None and not target.startswith(("http://", "https://")) and not (base / target).exists():
            r.error("image-missing", where, f"image file {target} not found")
        if not alt:
            r.error("image-alt", where, f"image {m.group(2)} has no alt text")
        elif len(alt) < 5:
            r.warn("image-alt", where, f"alt text '{alt}' for {m.group(2)} is too short to be useful")


def _outside_code(text: str):
    """Yield (line_number, line) for lines outside fenced code blocks (examples may legitimately show TODOs)."""
    fence = False
    for n, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
            continue
        if not fence:
            yield n, line


INLINE_CODE_RE = re.compile(r"`[^`]*`")
ALLOW_PLACEHOLDER_WORDS = "<!-- kb:allow-placeholder-words -->"  # only for lessons whose topic is placeholders (CX-L02)


def _placeholders(text: str, where: str, r: Report) -> None:
    if ALLOW_PLACEHOLDER_WORDS in text:
        return
    for n, line in _outside_code(text):
        if PLACEHOLDER_RE.search(INLINE_CODE_RE.sub("", line)):
            r.error("placeholder", f"{where}:{n}", f"unfilled placeholder: {line.strip()[:80]}")


def validate_brief(path: Path, lesson: dict | None = None, catalogue: dict | None = None,
                   template: bool = False) -> Report:
    r = Report(f"brief {path}")
    where = str(path)
    if not path.exists():
        r.error("missing-file", where, "brief.md not found")
        return r
    text = path.read_text(encoding="utf-8")
    fm, body = split_front_matter(text)
    if fm is None:
        err = front_matter_error(text)
        r.error("front-matter", where, "missing or invalid YAML front matter" + (f" ({err})" if err else ""))
        return r
    _check_sections(body, BRIEF_SECTIONS, where, r)
    _check_heading_levels(body, where, r)
    if template:
        from json import loads

        from .common import SCHEMA_DIR
        req = loads((SCHEMA_DIR / "brief.schema.json").read_text())["required"]
        for k in req:
            if k not in fm:
                r.error("front-matter", where, f"template is missing key '{k}'")
        return r
    schema_issues("brief", fm, where, r)
    _placeholders(body, where, r)
    if r.errors:
        return r
    approved = fm["brief_status"] == "approved"
    if approved != bool(fm["approval"]["approved_by"] and fm["approval"]["approved_on"]):
        r.error("brief-approval", where, "brief_status 'approved' requires approved_by and approved_on (and only then)")
    if lesson is not None:
        from .status import at_least
        for key_fm, key_m in (("lesson_id", "id"), ("outcomes", "outcomes"), ("prerequisites", "prerequisites"),
                              ("duration_minutes", "duration_minutes"), ("difficulty", "difficulty")):
            if fm[key_fm] != lesson[key_m]:
                r.error("brief-manifest-mismatch", where, f"{key_fm}={fm[key_fm]!r} but manifest has {lesson[key_m]!r}")
        if fm.get("recommended", []) != lesson["recommended"]:
            r.error("brief-manifest-mismatch", where, "recommended differs from manifest")
        if fm["title"] != lesson["title"]:
            r.warn("brief-title", where, f"title differs from manifest ('{lesson['title']}')")
        if approved != at_least(lesson["status"], "brief_approved"):
            r.error("brief-status", where, f"brief_status {fm['brief_status']} inconsistent with lesson status {lesson['status']}")
    if catalogue is not None:
        res = {x["id"]: x for x in catalogue.get("resources", [])}
        for rid in fm["resources_to_verify"] + [d["resource_id"] for d in fm["datasets"] if d.get("resource_id")]:
            if rid not in res:
                r.error("unknown-resource", where, f"{rid} not in resources/catalogue.yaml")
            elif not fully_verified(res[rid]):
                (r.error if approved else r.warn)("unverified-resource", where,
                                                   f"{rid} is {res[rid]['status']}; an approved brief needs "
                                                   "url-and-licence-verified resources (D-012, C2)")
        for d in fm["datasets"]:
            if d["license_status"] == "unverified":
                (r.error if approved else r.warn)("unverified-dataset", where, f"dataset {d['name']} licence unverified")
    return r


def validate_lesson_md(path: Path, lesson: dict | None = None, catalogue: dict | None = None,
                       template: bool = False) -> Report:
    r = Report(f"lesson {path}")
    where = str(path)
    text = path.read_text(encoding="utf-8")
    fm, body = split_front_matter(text)
    if fm is None:
        err = front_matter_error(text)
        r.error("front-matter", where, "missing or invalid YAML front matter" + (f" ({err})" if err else ""))
        return r
    _check_sections(body, LESSON_SECTIONS, where, r, OPTIONAL_LESSON_SECTIONS)
    _check_heading_levels(body, where, r)
    _check_images(body, where, r, None if template else path.parent)
    ex = section_text(body, "Exercises")
    ex_h3 = [t for lvl, t, _ in headings(ex) if lvl == 3]
    for lvl in EXERCISE_LEVELS:
        if lvl not in ex_h3:
            r.error("exercise-levels", where, f"Exercises section needs '### {lvl}'")
    mistakes = [t for lvl, t, _ in headings(section_text(body, "Common mistakes")) if lvl == 3]
    if not template and not 3 <= len(mistakes) <= 5:
        r.error("mistake-count", where, f"{len(mistakes)} common mistakes (### headings); need 3-5")
    if "colab.research.google.com" not in body:
        r.error("colab-link", where, "no 'Open in Colab' link found")
    if template:
        from json import loads

        from .common import SCHEMA_DIR
        for k in loads((SCHEMA_DIR / "lesson.schema.json").read_text())["required"]:
            if k not in fm:
                r.error("front-matter", where, f"template is missing key '{k}'")
        return r
    schema_issues("lesson", fm, where, r)
    _placeholders(text, where, r)
    links = LINK_RE.findall(section_text(body, "Go deeper"))
    if not 2 <= len(links) <= 3:
        r.error("resource-count", where, f"'Go deeper' has {len(links)} links; need 2-3")
    if catalogue is not None and isinstance(fm.get("resources"), list):
        res = {x["id"]: x for x in catalogue.get("resources", [])}
        for rid in fm["resources"]:
            if rid not in res:
                r.error("unknown-resource", where, f"{rid} not in catalogue")
            elif res[rid]["url"] not in links:
                r.error("resource-link", where, f"{rid} ({res[rid]['url']}) is not linked in 'Go deeper'")
            if rid in res and not fully_verified(res[rid]):
                r.error("unverified-resource", where,
                        f"{rid} is {res[rid]['status']}; lessons may cite only url-and-licence-verified resources")
    brief = path.parent / "brief.md"
    if brief.exists():
        bfm, _ = split_front_matter(brief.read_text(encoding="utf-8"))
        if bfm and bfm.get("objectives") != fm.get("objectives"):
            r.error("objectives-mismatch", where, "objectives differ from the approved brief")
    if (path.parent / fm.get("notebook", "")).is_file() is False:
        r.error("missing-file", where, f"notebook {fm.get('notebook')} not found next to lesson.md")
    if lesson is not None:
        for key in ("id", "module", "outcomes", "prerequisites", "duration_minutes", "difficulty", "resources"):
            mkey = "id" if key == "module" else key
            if key == "module":
                if fm.get("module") != lesson["id"].rsplit("-L", 1)[0]:
                    r.error("lesson-manifest-mismatch", where, "module does not match lesson id")
            elif fm.get(key) != lesson.get(mkey):
                r.error("lesson-manifest-mismatch", where, f"{key}={fm.get(key)!r} but manifest has {lesson.get(mkey)!r}")
    return r


def validate_quiz(path: Path, lesson_id: str | None = None, template: bool = False) -> Report:
    r = Report(f"quiz {path}")
    where = str(path)
    data = load_yaml(path)
    if template:
        if not isinstance(data, dict) or "questions" not in data:
            r.error("schema", where, "template must define 'questions'")
        return r
    schema_issues("quiz", data, where, r)
    if r.errors:
        return r
    if lesson_id and data["lesson_id"] != lesson_id:
        r.error("quiz-lesson", where, f"lesson_id {data['lesson_id']} != {lesson_id}")
    for i, q in enumerate(data["questions"], start=1):
        w = f"{where}#{q['id']}"
        if q["id"] != f"q{i}":
            r.error("quiz-id", w, f"expected q{i}")
        t, ans, opts = q["type"], q["answer"], q.get("options")
        if t == "single-choice":
            if not opts or not isinstance(ans, int) or isinstance(ans, bool) or not 0 <= ans < len(opts):
                r.error("quiz-answer", w, "single-choice needs options and an integer answer index within range")
        elif t == "multiple-choice":
            ok = bool(opts) and isinstance(ans, list) and ans and len(set(ans)) == len(ans) and \
                all(isinstance(a, int) and not isinstance(a, bool) and 0 <= a < len(opts) for a in ans)
            if not ok:
                r.error("quiz-answer", w, "multiple-choice needs options and a list of distinct valid indices")
        elif t == "true-false":
            if not isinstance(ans, bool):
                r.error("quiz-answer", w, "true-false answer must be true or false")
        elif t == "predict-output":
            if not q.get("code") or not isinstance(ans, str):
                r.error("quiz-answer", w, "predict-output needs 'code' and a string answer")
            elif os.environ.get("KB_NO_EXEC") == "1":
                r.warn("quiz-not-executed", w, "KB_NO_EXEC=1: predict-output answer not executed")
            else:
                actual = _run_predict(q["code"])
                if actual is _TIMED_OUT:
                    r.error("quiz-code-timeout", w, f"quiz code did not finish within {PREDICT_TIMEOUT_SECONDS} s")
                elif actual is None:
                    r.error("quiz-code", w, "quiz code raised an exception")
                elif actual.strip() != ans.strip():
                    r.error("quiz-answer-wrong", w, f"code prints {actual.strip()!r}, answer says {ans.strip()!r}")
        if opts and len(set(opts)) != len(opts):
            r.error("quiz-options", w, "duplicate options")
    covered = {q["objective"] for q in data["questions"]}
    for o in (1, 2, 3):
        if o not in covered:
            r.error("quiz-objective", where, f"no question assesses objective {o}")
    return r


# Generous: the first `import torch` on a cold or busy machine can take well over 10 s (a 10 s limit caused
# intermittent false failures of M05B-L02 q1).
PREDICT_TIMEOUT_SECONDS = 60
_TIMED_OUT = object()


def _run_predict(code: str):
    """Run a small predict-output snippet in a subprocess so quiz answers are tested, not assumed.
    Returns its stdout, None if it raised, or _TIMED_OUT."""
    import subprocess
    import sys
    try:
        out = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True,
                             timeout=PREDICT_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        return _TIMED_OUT
    return out.stdout if out.returncode == 0 else None


def validate_exercises(path: Path, lesson_id: str | None = None, template: bool = False) -> Report:
    r = Report(f"exercises {path}")
    where = str(path)
    data = load_yaml(path)
    if template:
        if not isinstance(data, dict) or "exercises" not in data:
            r.error("schema", where, "template must define 'exercises'")
        return r
    schema_issues("exercises", data, where, r)
    if r.errors:
        return r
    if lesson_id and data["lesson_id"] != lesson_id:
        r.error("exercise-lesson", where, f"lesson_id {data['lesson_id']} != {lesson_id}")
    ids = [e["id"] for e in data["exercises"]]
    for i in {x for x in ids if ids.count(x) > 1}:
        r.error("duplicate-id", where, f"exercise id {i} repeated")
    levels = {e["level"] for e in data["exercises"]}
    for lvl in ("warm-up", "practice", "challenge"):
        if lvl not in levels:
            r.error("exercise-levels", where, f"no {lvl} exercise")
    for e in data["exercises"]:
        try:
            compile(e["solution"], f"<solution {e['id']}>", "exec")
        except SyntaxError as exc:
            r.error("solution-syntax", f"{where}#{e['id']}", str(exc))
    return r
