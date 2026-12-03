"""One PDF per module with WeasyPrint: title page, lessons in order, licence notice."""
from __future__ import annotations

import html
import re
from pathlib import Path

import markdown

from .render import fix_list_spacing
from .model import Lesson, Module, Site, STATUS_LABEL, load_site

CSS = """
@page { size: A4; margin: 2cm 1.8cm 2.2cm; @bottom-center { content: counter(page); font-size: 9pt; color: #444; }
  @top-right { content: string(modtitle); font-size: 8pt; color: #666; } }
@page :first { @bottom-center { content: none; } @top-right { content: none; } }
html { font-family: "DejaVu Sans", "Liberation Sans", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #111; }
h1 { font-size: 20pt; margin: 0 0 .6em; break-before: page; bookmark-level: 1; }
h2 { font-size: 14.5pt; margin: 1.4em 0 .4em; bookmark-level: 2; break-after: avoid; }
h3 { font-size: 12pt; margin: 1.1em 0 .3em; bookmark-level: 3; break-after: avoid; }
h4 { font-size: 10.5pt; break-after: avoid; }
.modname { string-set: modtitle content(); }
.title-page h1 { break-before: auto; font-size: 28pt; margin-top: 5cm; }
.title-page .sub { font-size: 13pt; color: #333; }
.title-page ol { line-height: 1.7; }
pre, code { font-family: "DejaVu Sans Mono", "Liberation Mono", monospace; font-size: 8.6pt; }
pre { background: #f3f3f6; border: 1px solid #bbb; border-radius: 3px; padding: 6px 8px; white-space: pre-wrap;
  overflow-wrap: anywhere; break-inside: avoid; }
:not(pre) > code { background: #f3f3f6; padding: 0 2px; }
table { border-collapse: collapse; width: 100%; margin: .6em 0; font-size: 9.5pt; break-inside: avoid; }
th, td { border: 1px solid #888; padding: 3px 6px; text-align: left; vertical-align: top; }
th { background: #e9e9ef; }
img { max-width: 100%; height: auto; }
details { margin: .5em 0; padding: .3em .8em; border-left: 3px solid #888; background: #fafafa; }
summary { font-weight: bold; }
a { color: #1a3fa0; text-decoration: none; }
a[href^="http"]::after { content: " (" attr(href) ")"; font-size: 8pt; color: #555; overflow-wrap: anywhere; }
.status { font-size: 9.5pt; color: #333; border: 1px solid #888; padding: 4px 8px; margin: 0 0 1em; }
.licence { break-before: page; }
"""

EXTS = ["tables", "fenced_code", "md_in_html", "toc", "attr_list", "admonition"]


_FONT_SHORTHAND = re.compile(r"font:\s*((?:italic|bold|normal)\s+)*(\d+(?:\.\d+)?)px\s+([\w-]+)\s*;")


def _svg_data_uri(path: Path) -> str:
    """WeasyPrint ignores the CSS `font:` shorthand inside SVG (labels vanish): expand it, embed as a data URI."""
    import base64

    def sub(m: re.Match) -> str:
        words = m.group(0)
        style = "italic" if "italic" in words else "normal"
        weight = "bold" if "bold" in words else "normal"
        return f"font-style:{style}; font-weight:{weight}; font-size:{m.group(2)}px; font-family:{m.group(3)};"

    text = _FONT_SHORTHAND.sub(sub, path.read_text(encoding="utf-8"))
    return "data:image/svg+xml;base64," + base64.b64encode(text.encode("utf-8")).decode("ascii")


def _src(base: Path, ref: str) -> str:
    target = (base / ref).resolve()
    if target.suffix.lower() == ".svg" and target.exists():
        return _svg_data_uri(target)
    return target.as_uri()


def _md(text: str, lesson_dir: Path | None = None) -> str:
    conv = markdown.Markdown(extensions=EXTS + ["codehilite"],
                             extension_configs={"codehilite": {"noclasses": True, "pygments_style": "default", "guess_lang": False},
                                                "toc": {"permalink": False}})
    out = conv.convert(text)
    out = out.replace("<details>", "<details open>")
    # relative links (notebook, other lessons) do not work in a PDF: keep the text only
    out = re.sub(r'<a href="(?!https?:|#|mailto:)[^"]*"[^>]*>(.*?)</a>', r"\1", out, flags=re.S)
    if lesson_dir is not None:
        out = re.sub(r'src="(?!https?:|data:|file:)([^"]+)"', lambda m: f'src="{_src(lesson_dir, m.group(1))}"', out)
    return out


def _lesson_html(l: Lesson, root: Path, idx: int) -> str:
    body = l.body
    body = re.sub(r"!\[([^\]]*)\]\((https?://[^)\s]+)\)", r"[\1 (external image, link only)](\2)", body)
    body = fix_list_spacing(body).replace("<details>", '<details markdown="1">')
    lines = body.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("# "):
            lines[i] = f"# {l.id} {line[2:]}"
            break
    status = html.escape(STATUS_LABEL.get(l.status, l.status))
    head = f'<div class="status">Review status: {status}. Time: about {l.duration_minutes} minutes. Difficulty: {html.escape(l.difficulty or "not set")}.</div>'
    h = _md("\n".join(lines), root / l.path)
    return h.replace("</h1>", "</h1>" + head, 1)


def module_html(site: Site, m: Module, notice_md: str) -> str:
    avail = [l for l in m.lessons if l.available]
    soon = [l for l in m.lessons if not l.available]
    toc = "".join(f"<li>{html.escape(l.id)} {html.escape(l.title)}</li>" for l in avail)
    parts = [f'<div class="title-page"><div class="modname">{html.escape(m.id)} {html.escape(m.title)}</div>'
             f'<p class="sub">Free AI/ML Knowledge Base</p><h1>{html.escape(m.id)} {html.escape(m.title)}</h1>'
             f'<p class="sub">{html.escape(m.summary)}</p><p>Lessons in this PDF:</p><ol>{toc}</ol>'
             f'<p>Licence: CC BY-SA 4.0 (text) and MIT (code). Independent project, not affiliated with any institution. '
             f'Licence notice at the end.</p></div>']
    for i, l in enumerate(avail):
        parts.append(f"<section>{_lesson_html(l, site.root, i)}</section>")
    if soon:
        items = "".join(f"<li>{html.escape(l.id)} {html.escape(l.title)}</li>" for l in soon)
        parts.append(f"<section><h1>Not yet available</h1><p>These lessons of {html.escape(m.id)} are planned but not written yet:</p><ul>{items}</ul></section>")
    notice = re.sub(r"\A# [^\n]*\n", "", notice_md)
    parts.append(f'<section class="licence"><h1>Licence and attribution notice</h1>{_md(notice)}</section>')
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(m.id)} {html.escape(m.title)}</title><style>{CSS}</style></head><body>{"".join(parts)}</body></html>'


def build_pdfs(root: Path, out_dir: Path, only: str | None = None) -> list[Path]:
    from weasyprint import HTML

    site = load_site(root)
    notice = (root / "NOTICE.md").read_text(encoding="utf-8")
    out_dir.mkdir(parents=True, exist_ok=True)
    made = []
    for m in site.modules:
        if only and m.id != only:
            continue
        if not any(l.available for l in m.lessons):
            continue
        path = out_dir / f"{m.dirname}.pdf"
        HTML(string=module_html(site, m, notice), base_url=str(root)).write_pdf(path)
        made.append(path)
    return made
