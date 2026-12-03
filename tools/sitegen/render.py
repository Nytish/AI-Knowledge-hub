"""Turns the loaded model into Markdown page sources (strings). Pure functions; no file writing."""
from __future__ import annotations

import html
import json
import os
import re

import markdown as _markdown

from .model import (Lesson, Module, Project, Site, STATUS_LABEL, colab_url, repository_configured)

SITE_TITLE = "Free AI/ML Knowledge Base"


# ---------------------------------------------------------------- paths and links

def lesson_doc(m: Module, l: Lesson) -> str:
    return f"modules/{m.dirname}/{l.dirname}/index.md"


def module_doc(m: Module) -> str:
    return f"modules/{m.dirname}/index.md"


def project_doc(p: Project) -> str:
    return f"projects/{p.dirname}/index.md"


def link(from_doc: str, to_doc: str) -> str:
    return os.path.relpath(to_doc, os.path.dirname(from_doc)).replace(os.sep, "/")


def lesson_label(l: Lesson) -> str:
    return f"{l.id} {l.title}"


def lesson_link(site: Site, from_doc: str, lesson_id: str) -> str:
    try:
        l = site.lesson(lesson_id)
    except KeyError:
        return lesson_id
    m = site.module(l.module_id)
    soon = "" if l.available else " (coming soon)"
    return f"[{lesson_label(l)}]({link(from_doc, lesson_doc(m, l))}){soon}"


def lesson_list_md(site: Site, from_doc: str, ids: list[str]) -> str:
    return ", ".join(lesson_link(site, from_doc, i) for i in ids)


def front_matter(title: str, extra: dict | None = None) -> str:
    lines = ["---", f"title: {json.dumps(title)}"]
    for k, v in (extra or {}).items():
        lines.append(f"{k}: {json.dumps(v)}")
    lines.append("---\n")
    return "\n".join(lines)


def minutes(n: int | None) -> str:
    return f"about {n} minutes" if n else "to be decided"


def module_prerequisites(site: Site, m: Module) -> list[Module]:
    ids = {site.lesson(p).module_id for l in m.lessons for p in l.prerequisites if _known(site, p)} - {m.id}
    return [x for x in site.modules if x.id in ids]


def _known(site: Site, lesson_id: str) -> bool:
    try:
        site.lesson(lesson_id)
        return True
    except KeyError:
        return False


# ---------------------------------------------------------------- lesson body processing

_FENCE = re.compile(r"^\s*(```|~~~)")
_EXT_IMG = re.compile(r"!\[([^\]]*)\]\((https?://[^)\s]+)\)")


def _outside_fences(lines: list[str]):
    inside = False
    for i, line in enumerate(lines):
        if _FENCE.match(line):
            inside = not inside
            yield i, line, True
            continue
        yield i, line, inside


def externalise_images(text: str) -> tuple[str, list[str]]:
    """Replace remote images by links so the built site never requests a third-party image."""
    found: list[str] = []

    def sub(m: re.Match) -> str:
        found.append(m.group(2))
        return f"[{m.group(1) or 'image'} (external image, link only)]({m.group(2)})"

    return _EXT_IMG.sub(sub, text), found


_LIST_ITEM = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+\S")


def fix_list_spacing(text: str) -> str:
    """Python-Markdown needs a blank line before a list that follows a paragraph line; GitHub-style sources omit it."""
    lines = text.split("\n")
    out: list[str] = []
    for i, line, fenced in _outside_fences(lines):
        if not fenced and out and _LIST_ITEM.match(line):
            prev = out[-1]
            if prev.strip() and not _LIST_ITEM.match(prev) and not prev.startswith((" ", "\t", ">", "|", "#")) and not _FENCE.match(prev):
                out.append("")
        out.append(line)
    return "\n".join(out)


def prepare_body(body: str) -> tuple[str, list[str]]:
    body, ext = externalise_images(body)
    body = fix_list_spacing(body)
    body = body.replace("<details>", '<details markdown="1">')
    return body, ext


def split_title(body: str) -> tuple[str | None, str]:
    """(first H1 line, remaining body). The summary box goes right after the H1."""
    lines = body.splitlines()
    for i, line, fenced in _outside_fences(lines):
        if not fenced and line.startswith("# "):
            return line, "\n".join(lines[i + 1:]).lstrip("\n")
    return None, body


def insert_before_section_after(body: str, after_h2: str, block: str) -> tuple[str, bool]:
    """Insert `block` before the first H2 that follows the H2 titled `after_h2`. False if there is no such H2."""
    lines = body.splitlines()
    seen = False
    for i, line, fenced in _outside_fences(lines):
        if fenced or not line.startswith("## "):
            continue
        if seen:
            lines[i:i] = [block, ""]
            return "\n".join(lines) + "\n", True
        if line[3:].strip().lower() == after_h2.lower():
            seen = True
    if seen:  # Exercises was the last H2
        return body.rstrip("\n") + "\n\n" + block + "\n", True
    return body, False


# ---------------------------------------------------------------- the in-browser runner block

_MD = _markdown.Markdown(extensions=["fenced_code", "tables"])


def task_html(task_md: str) -> str:
    _MD.reset()
    return _MD.convert(fix_list_spacing(task_md))


def runner_block(lesson: Lesson, doc: str, runtime_present: bool, offline: bool) -> str:
    data = [{"id": e.id, "level": e.level, "title": e.title, "task_html": task_html(e.task_md),
             "starter": e.starter, "check": e.check} for e in lesson.exercises]
    payload = (json.dumps(data, ensure_ascii=True).replace("<", "\\u003c").replace(">", "\\u003e")
               .replace("&", "\\u0026"))
    rel_assets = link(doc, "assets/runner/ui.js")
    runtime = "offline" if offline else ("present" if runtime_present else "absent")
    return f"""## Try it in your browser

You can practise the exercises of this lesson right here. No account is needed, and your code is not sent anywhere: it runs inside your browser tab.

<section class="kb-runner" data-runtime="{runtime}" data-timeout="5" aria-labelledby="kb-run-title">
<h3 id="kb-run-title" class="kb-runner__title">Exercise runner</h3>
<div class="kb-runner__limits">
<p><strong>Limitations</strong></p>
<ul>
<li>Python is not downloaded when this page opens. The first time you press Run it downloads the Python runtime once (about 6 MB if your connection compresses files, up to about 14 MB if not), then your browser keeps it.</li>
<li>Only Python's standard library works here. There is no <code>input()</code>, no internet access and no files. Everything else needs Colab or Python on your own computer.</li>
<li>Code that runs longer than 5 seconds is stopped. You can also press Stop at any time.</li>
<li>This runs Python 3.14 in your browser; the notebooks are written for Python 3.12. For this lesson the results are the same. It needs a modern browser with WebAssembly.</li>
</ul>
</div>
<div class="kb-runner__ui" hidden>
<label for="kb-exercise">Exercise</label>
<select id="kb-exercise"></select>
<div id="kb-task" class="kb-runner__task"></div>
<label for="kb-code">Your Python code (press Tab to leave this box)</label>
<textarea id="kb-code" spellcheck="false" autocomplete="off" autocapitalize="off" rows="10"></textarea>
<div class="kb-runner__buttons">
<button type="button" id="kb-run" class="kb-btn kb-btn--primary">Run</button>
<button type="button" id="kb-check" class="kb-btn">Check my answer</button>
<button type="button" id="kb-stop" class="kb-btn" disabled>Stop</button>
<button type="button" id="kb-reset" class="kb-btn">Reset to starter code</button>
</div>
<p id="kb-status" class="kb-runner__status" role="status"></p>
<h4 id="kb-out-h">Output</h4>
<div id="kb-output" class="kb-runner__output" role="log" aria-live="polite" aria-labelledby="kb-out-h" tabindex="0"></div>
</div>
<noscript><p><strong>The runner needs JavaScript.</strong> You can still read this lesson, and do the exercises in the notebook.</p></noscript>
<script type="application/json" id="kb-runner-data">{payload}</script>
</section>
<script defer src="{rel_assets}"></script>
"""


# ---------------------------------------------------------------- pages

def lesson_page(site: Site, m: Module, l: Lesson, *, runtime_present: bool, offline: bool = False) -> tuple[str, list[str]]:
    doc = lesson_doc(m, l)
    warnings: list[str] = []
    head = front_matter(lesson_label(l))
    if not l.available:
        return head + coming_soon_lesson(site, m, l, doc), warnings
    body, ext = prepare_body(l.body)
    for url in ext:
        warnings.append(f"{l.id}: external image replaced by a link: {url}")
    h1, rest = split_title(body)
    h1 = h1 or f"# {l.title}"
    objectives = "".join(f"\n        {i}. {objective_text(o)}" for i, o in enumerate(l.objectives, 1))
    prereq = lesson_list_md(site, doc, l.prerequisites) or "none"
    rows = [
        f"    - **Time:** {minutes(l.duration_minutes)}",
        f"    - **Difficulty:** {l.difficulty or 'not set'}",
        f"    - **Prerequisites:** {prereq}",
    ]
    if l.recommended:
        rows.append(f"    - **Recommended first:** {lesson_list_md(site, doc, l.recommended)}")
    if objectives:
        rows.append(f"    - **You will be able to:**\n{objectives}")
    rows.append(f"    - **Review status:** {STATUS_LABEL.get(l.status, l.status)}")
    box = '!!! info "At a glance"\n' + "\n".join(rows) + "\n"
    colab = colab_url(site.repository, site.branch, l.path)
    buttons = []
    if l.has_notebook:
        buttons.append('[Download notebook](notebook.ipynb){ .md-button .md-button--primary download }')
        buttons.append(f'[Open in Google Colab]({colab}){{ .md-button target=_blank rel="noopener noreferrer" }}')
    if l.runner:
        buttons.append("[Try it in your browser](#try-it-in-your-browser){ .md-button }")
    btn_md = "\n".join(buttons)
    notes = ""
    if l.has_notebook and not repository_configured(site.repository):
        notes += ("\n!!! warning \"Colab link not active yet\"\n    The Colab button points to the project's public repository, "
                  "which has not been created yet (`OWNER` is a placeholder). Download the notebook instead.\n")
    if l.status != "published":
        notes += (f"\n!!! note \"Review status: {STATUS_LABEL.get(l.status, l.status)}\"\n"
                  "    This lesson has not finished every review step yet. Please report anything that is unclear or wrong.\n")
    if l.runner:
        block = runner_block(l, doc, runtime_present, offline)
        body_text, ok = insert_before_section_after(rest, "Exercises", block)
        if not ok:
            body_text = rest + "\n\n" + block
    else:
        body_text = rest
    return head + f"{h1}\n\n{box}\n{btn_md}\n{notes}\n{body_text}\n", warnings


def coming_soon_lesson(site: Site, m: Module, l: Lesson, doc: str) -> str:
    out = [f"# {l.title}\n",
           '!!! warning "Coming soon"\n    This lesson has not been written yet. Nothing is shown here until it has been '
           "written and reviewed. The list below is the plan.\n",
           f"**Module:** [{m.id} {m.title}]({link(doc, module_doc(m))})  \n"
           f"**Status:** {STATUS_LABEL.get(l.status, l.status)}  \n"
           f"**Prerequisites:** {lesson_list_md(site, doc, l.prerequisites) or 'none'}"]
    if l.recommended:
        out[-1] += f"  \n**Recommended first:** {lesson_list_md(site, doc, l.recommended)}"
    if l.duration_minutes:
        out[-1] += f"  \n**Planned time:** {minutes(l.duration_minutes)}"
    out[-1] += "\n"
    if l.objectives:
        out.append("## Planned objectives\n")
        out.append("\n".join(f"{i}. {o}" for i, o in enumerate(l.objectives, 1)) + "\n")
    outs = [o for o in m.outcomes if o["id"] in l.outcomes]
    if outs:
        out.append("## Module outcome this lesson belongs to\n")
        out.append("\n".join(f"- {o['text']}" for o in outs) + "\n")
    return "\n".join(out)


def module_page(site: Site, m: Module, pdf_available: bool) -> str:
    doc = module_doc(m)
    avail = [l for l in m.lessons if l.available]
    pre = module_prerequisites(site, m)
    pre_md = ", ".join(f"[{p.id} {p.title}]({link(doc, module_doc(p))})" for p in pre) or "none"
    out = [front_matter(f"{m.id} {m.title}"), f"# {m.id} {m.title}\n", f"{m.summary}\n",
           '!!! info "At a glance"',
           f"    - **Lessons available:** {len(avail)} of {len(m.lessons)}",
           f"    - **Builds on (other modules):** {pre_md}"]
    prj = [p for p in site.projects if p.module == m.id]
    for p in prj:
        out.append(f"    - **Project:** [{p.title}]({link(doc, project_doc(p))})" + ("" if p.available else " (coming soon)"))
    out.append("")
    if pdf_available:
        out.append(f"[Download this module as PDF]({link(doc, 'downloads/pdf/' + m.dirname + '.pdf')}){{ .md-button }}\n")
    if m.outcomes:
        out.append("## What you will be able to do\n")
        out.append("\n".join(f"- {o['text']}" for o in m.outcomes) + "\n")
    out.append("## Lessons\n")
    out.append("| Lesson | Time | Status |\n|---|---|---|")
    for l in m.lessons:
        status = STATUS_LABEL.get(l.status, l.status) if l.available else "Coming soon"
        t = f"{l.duration_minutes} min" if l.duration_minutes else "-"
        out.append(f"| [{lesson_label(l)}]({link(doc, lesson_doc(m, l))}) | {t} | {status} |")
    out.append("")
    if prj:
        out.append("## Project\n")
        for p in prj:
            note = "" if p.available else " Coming soon."
            out.append(f"- [{p.title}]({link(doc, project_doc(p))}) ({p.tier}).{note}")
        out.append("")
    return "\n".join(out)


def modules_index_page(site: Site) -> str:
    doc = "modules/index.md"
    out = [front_matter("Modules"), "# Modules\n",
           "Every module, with how many of its lessons you can read today.\n",
           "| Module | Lessons available | Summary |\n|---|---|---|"]
    for m in site.modules:
        n = sum(1 for l in m.lessons if l.available)
        out.append(f"| [{m.id} {m.title}]({link(doc, module_doc(m))}) | {n} of {len(m.lessons)} | {m.summary} |")
    return "\n".join(out) + "\n"


_OBJ_PREFIX = "you will be able to "


def objective_text(o: str) -> str:
    """Objectives are written as full sentences ("You will be able to explain ..."). Under the heading
    "You will be able to:" the prefix would repeat, so drop it and capitalise the rest."""
    o = str(o).strip()
    if o.lower().startswith(_OBJ_PREFIX):
        o = o[len(_OBJ_PREFIX):]
        o = o[:1].upper() + o[1:]
    return o


def paths_page(site: Site) -> str:
    doc = "learning-path.md"
    out = [front_matter("Learning path"), "# Learning path\n",
           "The modules are listed from beginner to advanced, in the order we recommend. Each lesson names its own "
           "prerequisites, so if you already know a topic you can skip ahead to the lesson you need.\n",
           ]
    if any(not l.available for l in site.lessons):
        out.append("Lessons marked *coming soon* are planned but not written yet. We never show placeholder content as if it were a lesson.\n")
    for i, m in enumerate(site.modules, 1):
        pre = module_prerequisites(site, m)
        n = sum(1 for l in m.lessons if l.available)
        out.append(f"## Step {i}: {m.id} {m.title}\n")
        out.append(f"{m.summary}\n")
        out.append(f"- **Lessons:** {n}" if n == len(m.lessons) else f"- **Lessons:** {len(m.lessons)} planned, {n} available now")
        out.append("- **Builds on:** " + (", ".join(f"[{p.id} {p.title}]({link(doc, module_doc(p))})" for p in pre) or "nothing (you can start here)"))
        prj = [p for p in site.projects if p.module == m.id]
        if prj:
            out.append("- **Project:** " + ", ".join(f"[{p.title}]({link(doc, project_doc(p))})" for p in prj))
        out.append(f"- [Open the {m.id} page]({link(doc, module_doc(m))})\n")
    return "\n".join(out)


def home_page(site: Site) -> str:
    doc = "index.md"
    avail = [l for l in site.lessons if l.available]
    first = avail[0] if avail else None
    start = ""
    if first:
        start = f"[Start with {lesson_label(first)}]({link(doc, lesson_doc(site.module(first.module_id), first))}){{ .md-button .md-button--primary }}\n"
    total = len(site.lessons)
    if len(avail) == total:
        ready = sum(1 for p in site.projects if p.available)
        status_note = ('!!! note "Where we are"\n'
                       f"    All {total} lessons and " + (f"all {ready}" if ready == len(site.projects) else f"{ready} of {len(site.projects)}")
                       + " projects can be read today. Each has passed an "
                       "AI-assisted educational review and technical checks;\n    the project owner's own review is still in "
                       "progress, so please report anything that is unclear or wrong.")
    else:
        status_note = ('!!! note "Where we are"\n'
                       f"    {len(avail)} of {total} planned lessons can be read today. The rest are listed as *coming soon* "
                       "with their planned\n    objectives, and are never shown as finished.")
    return front_matter("Home") + f"""# Free AI/ML Knowledge Base

Free, practical AI and machine-learning education for everyone: from zero background to building, evaluating and
demonstrating real projects. **You do not need an account, a payment or any software to start reading.**

{start}[See the learning path]({link(doc, 'learning-path.md')}){{ .md-button }}

{status_note}

## Three ways to learn

You choose how much to set up. Every lesson works at level 1.

1. **Read.** Every lesson is a web page with the code and the output it really produces, plus a self-check quiz. No account, no installation, works on a phone.
2. **Run Python in your browser.** Lessons that only need Python's standard library have an exercise runner on the page. No account; your code never leaves your browser. The Python runtime downloads only after you press Run for the first time.
3. **Use the full notebooks.** Download a notebook and run it with Jupyter on your computer, or open it in Google Colab (a free Google account is needed for Colab only).

## How to start

1. Open the [learning path]({link(doc, 'learning-path.md')}) and begin with the first module.
2. In each lesson, read the **At a glance** box: it tells you the time, the prerequisites and what you will be able to do.
3. Do the exercises, then the five-question self-check quiz at the end.

## What you can rely on

- **No tracking:** no analytics, no cookies, no third-party requests. See [About, licences and privacy]({link(doc, 'about.md')}).
- **Open licences:** lessons are CC BY-SA 4.0 and code is MIT. You can reuse and adapt them with attribution.
- **Honest status:** every lesson shows how far it has been reviewed.
- **Search:** use the search box at the top of every page. It works in your browser, without sending your query anywhere.
- **Offline use:** PDFs per module and an offline copy of the whole site can be built from the repository (see the About page).
"""


def about_page(site: Site, notice_md: str, runtime_licence: bool) -> str:
    licence_link = "[Pyodide licence text (MPL-2.0)](assets/licenses/pyodide-MPL-2.0.txt)" if runtime_licence else "Pyodide (MPL-2.0)"
    notice = re.sub(r"\A# [^\n]*\n", "", notice_md).strip()
    notice = re.sub(r"(?m)^## ", "### ", notice)
    return front_matter("About, licences and privacy") + f"""# About, licences and privacy

## Privacy

This website has **no analytics, no tracking, no advertising and no cookies**. It makes no requests to other
websites: fonts, scripts, styles, the search index and the Python runtime are all served from this site.

- Your search text and the Python code you type in the exercise runner stay in your browser.
- The only data this site keeps is in your own browser's local storage: your choice of light or dark colours, and the theme's search settings. It is never sent anywhere. Clearing your browser's site data removes it.
- Links to other websites (for example *Open in Google Colab*) leave this site; those sites have their own privacy rules. Colab needs a Google account, this site does not.

## Licences

{notice}

### Components of this website
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) (MIT) and MkDocs (BSD-2-Clause) build the pages.
- The in-browser Python runner uses Pyodide (MPL-2.0), self-hosted: {licence_link}.
"""


def projects_index_page(site: Site) -> str:
    doc = "projects/index.md"
    out = [front_matter("Projects"), "# Projects\n",
           "Each module ends with a project. Projects are assessed with a rubric you can use to check your own work. "
           "A public demo is always optional.\n", "| Project | Module | Type | Status |\n|---|---|---|---|"]
    for p in site.projects:
        m = site.module(p.module)
        out.append(f"| [{p.id} {p.title}]({link(doc, project_doc(p))}) | {m.id} | {p.tier} | {'Available' if p.available else 'Coming soon'} |")
    return "\n".join(out) + "\n"


def project_page(site: Site, p: Project) -> str:
    doc = project_doc(p)
    m = site.module(p.module)
    out = [front_matter(f"{p.id} {p.title}")]
    prereq = lesson_list_md(site, doc, p.prerequisites) or "none"
    if not p.available:
        out.append(f"# {p.title}\n")
        out.append('!!! warning "Coming soon"\n    This project is not ready yet. Nothing is shown here until it has been written and reviewed.\n')
        out.append(f"**Module:** [{m.id} {m.title}]({link(doc, module_doc(m))})  \n**Type:** {p.tier}  \n**Prerequisite lessons:** {prereq}\n")
        return "\n".join(out)
    body, _ = prepare_body(p.brief_body or "")
    h1, rest = split_title(body)
    out.append((h1 or f"# {p.title}") + "\n")
    meta = p.brief_meta
    rows = [f"    - **Module:** [{m.id} {m.title}]({link(doc, module_doc(m))})", f"    - **Type:** {p.tier}",
            f"    - **Prerequisite lessons:** {prereq}"]
    if meta.get("estimated_hours"):
        rows.append(f"    - **Estimated time:** about {meta['estimated_hours']} hours")
    rows.append(f"    - **Review status:** {STATUS_LABEL.get(p.status, p.status)}")
    out.append('!!! info "At a glance"\n' + "\n".join(rows) + "\n")
    buttons = []
    if p.has_starter:
        buttons.append('[Download starter notebook](starter.ipynb){ .md-button .md-button--primary download }')
        colab = colab_url(site.repository, site.branch, f"projects/{p.id}").replace("/notebook.ipynb", "/starter.ipynb")
        buttons.append(f'[Open starter in Google Colab]({colab}){{ .md-button target=_blank rel="noopener noreferrer" }}')
    if p.has_solution:
        buttons.append('[Reference solution (try the project first)](reference-solution.ipynb){ .md-button download }')
    if buttons:
        out.append("\n".join(buttons) + "\n")
    if p.has_starter and not repository_configured(site.repository):
        out.append("!!! warning \"Colab link not active yet\"\n    The Colab button points to the project's public repository, "
                   "which has not been created yet (`OWNER` is a placeholder). Download the starter notebook instead.\n")
    out.append(rest + "\n")
    if p.rubric:
        out.append(rubric_md(p.rubric))
    return "\n".join(out)


def rubric_md(rubric: dict) -> str:
    out = ["## Assessment rubric\n"]
    if rubric.get("pass_threshold") is not None:
        total = sum(max(l["score"] for l in c["levels"]) for c in rubric.get("criteria", []))
        out.append(f"A score of **{rubric['pass_threshold']}** out of {total} or more passes.\n")
    for c in rubric.get("criteria", []):
        out.append(f"### {c['name']}\n")
        out.append("| Score | What it looks like |\n|---|---|")
        for lv in sorted(c["levels"], key=lambda x: x["score"]):
            out.append(f"| {lv['score']} | {html.escape(str(lv['descriptor']), quote=False).replace('|', '/')} |")
        out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------- navigation

def build_nav(site: Site) -> list:
    nav: list = [{"Home": "index.md"}, {"Learning path": "learning-path.md"}]
    modules: list = ["modules/index.md"]
    for m in site.modules:
        entries: list = [module_doc(m)]
        for l in m.lessons:
            label = lesson_label(l) + ("" if l.available else " (coming soon)")
            entries.append({label: lesson_doc(m, l)})
        modules.append({f"{m.id} {m.title}": entries})
    nav.append({"Modules": modules})
    projects: list = ["projects/index.md"]
    for p in site.projects:
        projects.append({f"{p.id} {p.title}" + ("" if p.available else " (coming soon)"): project_doc(p)})
    nav.append({"Projects": projects})
    nav.append({"About": "about.md"})
    return nav
