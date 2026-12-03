from kb.changed import plan
from kb.cli import main


def test_plan_maps_files_to_lessons(real_manifest):
    p = plan(["content/m01-python-fundamentals/m01-l01-variables-and-data-types/notebook.ipynb", "README.md"],
             real_manifest)
    assert p["lessons"] == ["M01-L01"] and not p["execute_all_notebooks"] and not p["docs_only"]


def test_plan_tool_change_runs_everything(real_manifest):
    assert plan(["tools/kb/notebooks.py"], real_manifest)["execute_all_notebooks"]


def test_plan_docs_only(real_manifest):
    p = plan(["docs/MAINTENANCE.md", "README.md"], real_manifest)
    assert p["docs_only"] and p["lessons"] == []


def test_cli_validate_all_passes(capsys):
    assert main(["validate-all"]) == 0
    assert "OVERALL: PASS" in capsys.readouterr().out


def test_cli_status_report(capsys):
    assert main(["status-report"]) == 0
    out = capsys.readouterr().out
    assert "M01-L01" in out and "Lesson status summary" in out


def test_cli_empty_manifest_fails_cleanly(tmp_path, capsys):
    (tmp_path / "curriculum").mkdir()
    (tmp_path / "curriculum" / "manifest.yaml").write_text("")
    assert main(["--root", str(tmp_path), "validate-curriculum"]) == 1
    assert "OVERALL: FAIL" in capsys.readouterr().out


def test_cli_strict_transitions_fail_without_base(capsys):
    assert main(["check-transitions", "--base", "no-such-ref", "--strict"]) == 1
    assert main(["check-transitions", "--base", "no-such-ref"]) == 0


def test_cli_manifest_missing_modules_clear_error(tmp_path, capsys):
    import yaml
    from conftest import mini_manifest
    m = mini_manifest()
    del m["modules"]
    (tmp_path / "curriculum").mkdir()
    (tmp_path / "curriculum" / "manifest.yaml").write_text(yaml.safe_dump(m))
    assert main(["--root", str(tmp_path), "validate-curriculum"]) == 1
    out = capsys.readouterr().out
    assert "ERROR   input-error manifest missing required key 'modules'" in out and "KeyError" not in out


def test_cli_config_warns_on_owner_placeholder(tmp_path):
    from kb.cli import cmd_config
    (tmp_path / "kb.yaml").write_text("repository: OWNER/free-ai-ml-knowledge-base\n", encoding="utf-8")
    assert "placeholder-config" in cmd_config(tmp_path).codes("warning")
    (tmp_path / "kb.yaml").write_text("repository: Nytish/AI-Knowledge-hub\n", encoding="utf-8")
    assert not cmd_config(tmp_path).codes("warning")
