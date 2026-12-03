import nbformat
import pytest

from conftest import needs_kernel
from kb.common import REPO_ROOT
from kb.notebooks import run_notebook, test_exercises as exercise_test, validate_notebook


def test_template_notebook_valid():
    r = validate_notebook(REPO_ROOT / "templates" / "notebook.ipynb", REPO_ROOT, template=True)
    assert r.ok, r.render()


def test_fixture_notebook_valid(sample_lesson, root):
    r = validate_notebook(sample_lesson / "notebook.ipynb", root, "M00-L01",
                          config={"repository": "OWNER/free-ai-ml-knowledge-base", "default_branch": "main"})
    assert r.ok, r.render()


def _edit(path, fn):
    nb = nbformat.read(str(path), as_version=4)
    fn(nb)
    nbformat.write(nb, str(path))


def test_outputs_must_be_cleared(sample_lesson, root):
    p = sample_lesson / "notebook.ipynb"
    _edit(p, lambda nb: nb.cells[1].update(execution_count=1))
    assert "outputs-not-cleared" in validate_notebook(p, root).codes("error")


def test_unpinned_install_rejected(sample_lesson, root):
    p = sample_lesson / "notebook.ipynb"
    _edit(p, lambda nb: nb.cells.insert(1, nbformat.v4.new_code_cell("!pip install pandas")))
    assert "unpinned-install" in validate_notebook(p, root).codes("error")
    _edit(p, lambda nb: nb.cells[1].update(source="!pip install -q pandas==2.2.3"))
    assert "unpinned-install" not in validate_notebook(p, root).codes("error")


def test_secret_in_notebook_rejected(sample_lesson, root):
    fake = "AKIA" + "ABCDEFGHIJKLMNOP"  # built at runtime so the repository itself never contains a key pattern
    p = sample_lesson / "notebook.ipynb"
    _edit(p, lambda nb: nb.cells.insert(1, nbformat.v4.new_code_cell(f"key = '{fake}'")))
    assert "secret" in validate_notebook(p, root).codes("error")


def test_colab_badge_must_point_to_this_file(sample_lesson, root):
    p = sample_lesson / "notebook.ipynb"
    _edit(p, lambda nb: nb.cells[0].update(source=nb.cells[0].source.replace("m00-l01-lesson-1", "other")))
    assert "colab-badge" in validate_notebook(p, root).codes("error")


def test_exercise_cells_must_pair(sample_lesson, root):
    p = sample_lesson / "notebook.ipynb"
    _edit(p, lambda nb: nb.cells.pop(3))  # remove the warm-up check cell
    assert "exercise-cells" in validate_notebook(p, root).codes("error")


@needs_kernel
def test_exercise_checks_fail_on_starter_and_pass_on_solution(sample_lesson):
    r = exercise_test(sample_lesson, timeout=120)
    assert r.ok, r.render()
    assert r.stats["exercises_tested"] == 3


@needs_kernel
def test_weak_check_detected(sample_lesson):
    p = sample_lesson / "notebook.ipynb"
    _edit(p, lambda nb: nb.cells[5].update(source="print('always passes')"))
    assert "check-too-weak" in exercise_test(sample_lesson, timeout=120).codes("error")


@needs_kernel
def test_wrong_solution_detected(sample_lesson):
    p = sample_lesson / "exercises.yaml"
    p.write_text(p.read_text().replace("doubled = 7 * 2", "doubled = 7 + 2"))
    assert "solution-fails" in exercise_test(sample_lesson, timeout=120).codes("error")


@needs_kernel
def test_template_exercise_machinery():
    r = exercise_test(REPO_ROOT / "templates", timeout=120)
    assert r.ok, r.render()


@needs_kernel
def test_run_notebook_reports_errors(sample_lesson):
    p = sample_lesson / "notebook.ipynb"
    assert run_notebook(p, timeout=120).ok
    _edit(p, lambda nb: nb.cells[1].update(source="1/0"))
    assert "cell-error" in run_notebook(p, timeout=120).codes("error")


@needs_kernel
def test_crashing_starter_reports_cell_error(sample_lesson):
    p = sample_lesson / "notebook.ipynb"
    _edit(p, lambda nb: nb.cells.insert(1, nbformat.v4.new_code_cell('summary = "Runs: " + 45')))
    assert "cell-error" in exercise_test(sample_lesson, timeout=120).codes("error")


@needs_kernel
def test_commented_crashing_starter_accepted(sample_lesson):
    p = sample_lesson / "notebook.ipynb"
    _edit(p, lambda nb: nb.cells.insert(1, nbformat.v4.new_code_cell('# summary = "Runs: " + 45\nsummary = "Runs: " + str(45)')))
    assert "cell-error" not in exercise_test(sample_lesson, timeout=120).codes("error")


@needs_kernel
def test_reference_solution_failing_check_is_an_error(tmp_path):
    nb = nbformat.v4.new_notebook()
    nb.cells = [nbformat.v4.new_code_cell("x = 1"),
                nbformat.v4.new_code_cell('assert x == 2, "Not yet. Hint: try again."', metadata={"tags": ["kb:check:ex1"]})]
    for name, expect_error in (("starter.ipynb", False), ("reference-solution.ipynb", True)):
        p = tmp_path / name
        nbformat.write(nb, str(p))
        assert ("cell-error" in run_notebook(p, timeout=120).codes("error")) is expect_error


@needs_kernel
def test_project_starter_check_that_passes_is_weak(tmp_path):
    nb = nbformat.v4.new_notebook()
    nb.cells = [nbformat.v4.new_code_cell("x = ..."),
                nbformat.v4.new_code_cell('assert True, "Not yet."', metadata={"tags": ["kb:check:ex1"]})]
    p = tmp_path / "starter.ipynb"
    nbformat.write(nb, str(p))
    assert "weak-check" in run_notebook(p, timeout=120).codes("error")
