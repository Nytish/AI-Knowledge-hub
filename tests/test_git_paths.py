"""Git-backed code paths (changed files, status transitions, run-lessons) against a throw-away repository."""
import subprocess

import pytest
import yaml

from conftest import mini_manifest
from kb.changed import changed_files
from kb.cli import main

GIT = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com"]


def _git(repo, *args):
    return subprocess.run([*GIT, "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


def _write_manifest(repo, m):
    (repo / "curriculum").mkdir(exist_ok=True)
    (repo / "curriculum" / "manifest.yaml").write_text(yaml.safe_dump(m))


@pytest.fixture
def repo(tmp_path):
    _git(tmp_path, "init", "-q")
    _write_manifest(tmp_path, mini_manifest())
    (tmp_path / "README.md").write_text("hi\n")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "first")
    return tmp_path, _git(tmp_path, "rev-parse", "HEAD")


def _set_status(repo, status):
    m = mini_manifest()
    m["modules"][0]["lessons"][0]["status"] = status
    _write_manifest(repo, m)
    _git(repo, "commit", "-q", "-am", f"status {status}")


def test_changed_files_since_base(repo):
    path, base = repo
    (path / "new.md").write_text("x\n")
    _git(path, "add", "new.md")
    _git(path, "commit", "-q", "-m", "second")
    assert changed_files(path, base) == ["new.md"]


def test_check_transitions_rejects_skip(repo, capsys):
    path, base = repo
    _set_status(path, "drafted")
    assert main(["--root", str(path), "check-transitions", "--base", base]) == 1
    assert "OVERALL: FAIL" in capsys.readouterr().out


def test_check_transitions_accepts_legal_step(repo, capsys):
    path, base = repo
    _set_status(path, "brief_draft")
    assert main(["--root", str(path), "check-transitions", "--base", base]) == 0
    assert "OVERALL: PASS" in capsys.readouterr().out


def test_run_lessons_nothing_to_run(repo, capsys):
    path, base = repo
    (path / "README.md").write_text("changed\n")
    _git(path, "commit", "-q", "-am", "docs")
    assert main(["--root", str(path), "run-lessons", "--base", base]) == 0
    assert "nothing-to-run" in capsys.readouterr().out


def test_changed_bad_base_clear_exit(repo):
    path, _ = repo
    with pytest.raises(SystemExit) as exc:
        main(["--root", str(path), "changed", "--base", "badref"])
    assert "cannot diff against 'badref'" in str(exc.value)
