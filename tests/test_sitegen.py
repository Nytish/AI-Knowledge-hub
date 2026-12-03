"""Tests for tools/sitegen (fast, no network). One end-to-end mkdocs build of the real repository is included."""
from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from kb.common import REPO_ROOT
from sitegen import build as sg_build
from sitegen import model, render
from sitegen.report import measure

PILOT = "M01-L01"


@pytest.fixture(scope="module")
def site():
    return model.load_site(REPO_ROOT)


@pytest.fixture(scope="module")
def src(tmp_path_factory, site):
    out = tmp_path_factory.mktemp("sitesrc") / "src"
    sg_build.generate_sources(site, out)
    return out


def nb(*cells):
    return {"cells": [{"cell_type": t, "source": s, "metadata": {}} for t, s in cells]}


# ---------------------------------------------------------------- stdlib detection
def test_stdlib_only_notebook():
    ok, reason = model.runner_decision(nb(("code", "import sys\nfrom collections import Counter\nprint(1)")))
    assert ok, reason


def test_third_party_import_disables_runner():
    ok, reason = model.runner_decision(nb(("code", "import numpy as np")))
    assert not ok and "numpy" in reason
    ok, _ = model.runner_decision(nb(("code", "import os\nfrom pandas import DataFrame")))
    assert not ok


def test_pip_magic_and_unsupported_stdlib_disable_runner():
    assert not model.runner_decision(nb(("code", "!pip install foo\nimport sys")))[0]
    ok, reason = model.runner_decision(nb(("code", "import sqlite3")))
    assert not ok and "sqlite3" in reason


def test_brief_override_false_wins():
    assert not model.runner_decision(nb(("code", "import sys")), override=False)[0]


# ---------------------------------------------------------------- Colab
def test_colab_url_formation():
    assert model.colab_url("OWNER/free-ai-ml-knowledge-base", "main", "content/m01/x") == (
        "https://colab.research.google.com/github/OWNER/free-ai-ml-knowledge-base/blob/main/content/m01/x/notebook.ipynb")
    assert not model.repository_configured("OWNER/x") and model.repository_configured("acme/x")


# ---------------------------------------------------------------- pilot and coming soon pages
def test_pilot_lesson_page(site, src):
    l = site.lesson(PILOT)
    assert l.available and l.stdlib_only and l.runner
    assert [e.id for e in l.exercises] == ["warm-up-1", "practice-1", "practice-2", "challenge-1"]
    page = (src / "modules/m01-python-fundamentals/m01-l01-variables-and-data-types/index.md").read_text(encoding="utf-8")
    assert "At a glance" in page and "Download notebook" in page
    assert f"colab.research.google.com/github/{site.repository}/blob/main/content/m01-python-fundamentals/m01-l01-variables-and-data-types/notebook.ipynb" in page
    assert "## Try it in your browser" in page and 'id="kb-runner-data"' in page
    assert page.index("## Exercises") < page.index("## Try it in your browser") < page.index("## Common mistakes")
    assert (src / "modules/m01-python-fundamentals/m01-l01-variables-and-data-types/notebook.ipynb").exists()
    assert (src / "modules/m01-python-fundamentals/m01-l01-variables-and-data-types/name-tags.svg").exists()
    assert "solution" not in page.lower().split("kb-runner-data")[1].split("</script>")[0]  # no reference solutions shipped


def test_runner_payload_is_valid_json(src):
    page = (src / "modules/m01-python-fundamentals/m01-l01-variables-and-data-types/index.md").read_text(encoding="utf-8")
    raw = page.split('id="kb-runner-data">')[1].split("</script>")[0]
    data = json.loads(raw)
    assert data[0]["id"] == "warm-up-1" and "assert" in data[0]["check"] and "..." in data[0]["starter"]
    assert "<" not in raw  # escaped so it cannot close the script tag


def test_coming_soon_lesson_page(site, src):
    # any lesson not yet drafted renders as "coming soon" (none left once the curriculum is complete)
    pending = [l for l in site.lessons if not l.available]
    if not pending:
        pytest.skip("every lesson is available")
    l = pending[0]
    hits = list(src.glob(f"modules/*/{l.path.rstrip('/').split('/')[-1]}/index.md")) if hasattr(l, "path") else []
    page = (hits[0] if hits else next(p for p in src.glob("modules/*/*/index.md") if l.id in p.read_text(encoding="utf-8"))).read_text(encoding="utf-8")
    assert "Coming soon" in page and "kb-runner" not in page
    assert "Download notebook" not in page and "notebook.ipynb" not in page


def test_coming_soon_lists_brief_objectives(tmp_path):
    root = make_repo(tmp_path, status="brief_approved", brief=True)
    s = model.load_site(root)
    text, _ = render.lesson_page(s, s.modules[0], s.lessons[0], runtime_present=False)
    assert "Planned objectives" in text and "Explain what a thing is" in text


def test_available_lesson_without_file_is_an_error(tmp_path):
    root = make_repo(tmp_path, status="drafted", brief=False, lesson=False)
    with pytest.raises(model.SitegenError):
        model.load_site(root)


def test_library_lesson_has_no_runner(tmp_path):
    root = make_repo(tmp_path, status="drafted", notebook_code="import numpy as np")
    s = model.load_site(root)
    l = s.lessons[0]
    assert l.available and not l.runner
    text, _ = render.lesson_page(s, s.modules[0], l, runtime_present=True)
    assert "kb-runner" not in text and "Download notebook" in text


def test_external_images_become_links():
    out, found = render.externalise_images("x ![Badge](https://example.org/a.svg) y ![ok](local.svg)")
    assert found == ["https://example.org/a.svg"] and "![Badge" not in out and "![ok](local.svg)" in out


def test_list_spacing_fix_and_fences():
    assert render.fix_list_spacing("Goals:\n1. a\n2. b") == "Goals:\n\n1. a\n2. b"
    fenced = "```text\nx\n- not a list\n```"
    assert render.fix_list_spacing(fenced) == fenced


# ---------------------------------------------------------------- navigation
def test_nav_order_matches_manifest(site):
    manifest = yaml.safe_load((REPO_ROOT / "curriculum/manifest.yaml").read_text(encoding="utf-8"))
    nav = render.build_nav(site)
    modules_nav = [e for e in nav if "Modules" in e][0]["Modules"]
    mod_entries = [e for e in modules_nav if isinstance(e, dict)]
    expected_modules = [m["id"] for m in sorted(manifest["modules"], key=lambda m: m["order"])]
    assert [list(e)[0].split()[0] for e in mod_entries] == expected_modules
    for entry, mod in zip(mod_entries, sorted(manifest["modules"], key=lambda m: m["order"])):
        items = list(entry.values())[0]
        lessons = [list(e)[0].split()[0] for e in items[1:]]
        assert lessons == [l["id"] for l in mod["lessons"]]
    assert [list(e)[0] for e in nav if isinstance(e, dict)][:2] == ["Home", "Learning path"]


def test_module_prerequisites_derived(site):
    m02 = site.module("M02")
    ids = [m.id for m in render.module_prerequisites(site, m02)]
    assert "M01" in ids and "M02" not in ids


def test_mkdocs_nav_files_exist(site, src):
    def walk(n):
        for e in n:
            if isinstance(e, str):
                yield e
            elif isinstance(e, dict):
                for v in e.values():
                    yield from walk(v) if isinstance(v, list) else [v]
    for doc in walk(render.build_nav(site)):
        assert (src / doc).exists(), doc


def test_projects_pages_for_every_manifest_project(site, src):
    assert site.projects
    for p in site.projects:
        assert (src / render.project_doc(p)).exists()


def test_project_brief_and_rubric_rendering(tmp_path):
    root = make_repo(tmp_path, status="proposed")
    d = root / "projects" / "PRJ-T1"
    d.mkdir(parents=True)
    (d / "brief.md").write_text("---\nproject_id: PRJ-T1\ntier: guided\nestimated_hours: 3\n---\n\n# Project: Demo\n\n## Goal\nBuild it.\n", encoding="utf-8")
    (d / "rubric.yaml").write_text(yaml.safe_dump({"project_id": "PRJ-T1", "pass_threshold": 2, "criteria": [
        {"id": "a", "name": "Clarity", "levels": [{"score": 0, "descriptor": "none"}, {"score": 2, "descriptor": "clear | good"}]}]}), encoding="utf-8")
    (d / "starter.ipynb").write_text("{}", encoding="utf-8")
    s = model.load_site(root)
    p = s.projects[0]
    assert not p.available  # a brief alone is not enough: the manifest says proposed
    assert "Coming soon" in render.project_page(s, p)
    p.status = "reviewed"
    assert p.available
    text = render.project_page(s, p)
    assert "## Goal" in text and "## Assessment rubric" in text and "| 2 | clear / good |" in text and "about 3 hours" in text
    assert "starter.ipynb" in text and "/projects/PRJ-T1/starter.ipynb" in text


# ---------------------------------------------------------------- generated site content
def test_home_about_pages(site, src):
    home = (src / "index.md").read_text(encoding="utf-8")
    assert "do not need an account" in home and "Three ways to learn" in home
    about = (src / "about.md").read_text(encoding="utf-8")
    assert "no analytics" in about.lower() and "CC BY-SA 4.0" in about and "independent" in about.lower()


def test_runtime_vendor_optional(site, tmp_path, monkeypatch):
    monkeypatch.setattr(sg_build, "vendor_dir", lambda root: tmp_path / "missing")
    out = tmp_path / "s"
    res = sg_build.generate_sources(site, out)
    assert not res.runtime_bundled and not (out / "assets/runner/vendor").exists()
    page = (out / "modules/m01-python-fundamentals/m01-l01-variables-and-data-types/index.md").read_text(encoding="utf-8")
    assert 'data-runtime="absent"' in page


def test_pdf_smoke(tmp_path):
    from sitegen import pdf
    made = pdf.build_pdfs(REPO_ROOT, tmp_path, only="M01")
    assert [p.name for p in made] == ["m01-python-fundamentals.pdf"]
    data = made[0].read_bytes()
    assert data.startswith(b"%PDF") and len(data) > 20_000


def test_end_to_end_build_strict_and_weight(tmp_path):
    res = sg_build.build_site(REPO_ROOT, tmp_path)
    html = res.site_dir / "modules/m01-python-fundamentals/m01-l01-variables-and-data-types/index.html"
    assert html.exists() and "Try it in your browser" in html.read_text(encoding="utf-8")
    assert (res.site_dir / "search/search_index.json").exists()
    rows = measure(res.site_dir)
    assert rows and max(r["gzip"] for r in rows) < 500 * 1024
    external = [l for l in html.read_text(encoding="utf-8").split('"') if l.startswith(("https://fonts.", "https://cdn", "https://unpkg"))]
    assert not external


# ---------------------------------------------------------------- helper: a tiny synthetic repository
def make_repo(tmp: Path, *, status: str, brief: bool = False, lesson: bool = True, notebook_code: str = "import sys") -> Path:
    root = tmp / "repo"
    lp = "content/m99-test/m99-l01-thing"
    folder = root / lp
    folder.mkdir(parents=True)
    manifest = {"modules": [{"id": "M99", "order": 0, "title": "Test", "summary": "s", "path": "content/m99-test", "status": "proposed",
                             "lessons": [{"id": "M99-L01", "title": "Thing", "status": status, "path": lp, "outcomes": [], "prerequisites": [],
                                          "recommended": [], "difficulty": "beginner", "duration_minutes": 60}]}],
                "outcomes": [], "projects": [{"id": "PRJ-T1", "module": "M99", "title": "Demo project", "tier": "guided",
                                              "prerequisites": ["M99-L01"], "status": "proposed"}]}
    (root / "curriculum").mkdir()
    (root / "curriculum/manifest.yaml").write_text(yaml.safe_dump(manifest), encoding="utf-8")
    (root / "kb.yaml").write_text("repository: acme/kb\ndefault_branch: main\n", encoding="utf-8")
    if brief:
        (folder / "brief.md").write_text("---\nobjectives:\n  - Explain what a thing is\n---\n# brief\n", encoding="utf-8")
    if lesson:
        (folder / "lesson.md").write_text("---\nid: M99-L01\ntitle: Thing\nobjectives: [Do a thing]\nduration_minutes: 60\ndifficulty: beginner\nnotebook: notebook.ipynb\n---\n\n# Thing\n\n## Exercises\nText.\n\n## Next\nMore.\n", encoding="utf-8")
        cells = [{"cell_type": "code", "source": notebook_code, "metadata": {}, "outputs": [], "execution_count": None},
                 {"cell_type": "markdown", "source": "### Ex\nDo it.", "metadata": {}},
                 {"cell_type": "code", "source": "x = ...", "metadata": {"tags": ["kb:starter:e1"]}, "outputs": [], "execution_count": None},
                 {"cell_type": "code", "source": "assert x == 1, 'Not yet. Hint: x'", "metadata": {"tags": ["kb:check:e1"]}, "outputs": [], "execution_count": None}]
        (folder / "notebook.ipynb").write_text(json.dumps({"cells": cells, "metadata": {}, "nbformat": 4, "nbformat_minor": 5}), encoding="utf-8")
    return root



def test_runner_allows_modules_the_notebook_writes_itself():
    from sitegen.model import runner_decision
    nb = {"cells": [
        {"cell_type": "code", "metadata": {}, "source": "open('fare_tools.py', 'w').write('def f():\\n    return 1\\n')"},
        {"cell_type": "code", "metadata": {}, "source": "import fare_tools\nimport importlib"},
    ]}
    ok, reason = runner_decision(nb)
    assert ok, reason
    nb["cells"][1]["source"] = "import numpy"
    assert not runner_decision(nb)[0]


def test_slim_search_index(tmp_path):
    (tmp_path / "search").mkdir()
    docs = [{"location": "a/", "title": "A", "text": "<p>Idea &amp; more</p><pre><code>x = 1</code></pre>"},
            {"location": "a/#self-check-quiz", "title": "Quiz", "text": "answer"},
            {"location": "a/#why-it-matters", "title": "Why", "text": "<p>Because</p>"}]
    (tmp_path / "search" / "search_index.json").write_text(json.dumps({"config": {}, "docs": docs}), encoding="utf-8")
    sg_build.slim_search_index(tmp_path)
    out = json.loads((tmp_path / "search" / "search_index.json").read_text(encoding="utf-8"))["docs"]
    assert [d["location"] for d in out] == ["a/", "a/#why-it-matters"]
    assert out[0]["text"] == "Idea & more" and out[1]["text"] == "Because"


def test_objective_prefix_not_repeated():
    assert render.objective_text("You will be able to explain a variable.") == "Explain a variable."
    assert render.objective_text("Explain a variable.") == "Explain a variable."


def test_measure_accepts_relative_site_dir(tmp_path, monkeypatch):
    # CI builds with a relative --build-dir; the report must not crash on it.
    site = tmp_path / "build" / "site"
    (site / "assets").mkdir(parents=True)
    (site / "assets" / "app.css").write_text("body{}", encoding="utf-8")
    (site / "index.html").write_text('<link rel="stylesheet" href="assets/app.css">', encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    rows = measure(Path("build/site"))
    assert rows[0]["assets"] == ["assets/app.css"]
