"""Unit tests for the Claude Code hook scripts: feed sample hook JSON on stdin, assert exit codes."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
HOOKS = ROOT / "scripts" / "hooks"


def run(script: str, event: dict, project: Path = ROOT) -> subprocess.CompletedProcess:
    env = dict(os.environ, CLAUDE_PROJECT_DIR=str(project))
    return subprocess.run([sys.executable, str(HOOKS / script)], input=json.dumps(event), capture_output=True,
                          text=True, env=env, timeout=120)


def bash(cmd: str, project: Path = ROOT) -> subprocess.CompletedProcess:
    return run("guard_bash.py", {"tool_name": "Bash", "tool_input": {"command": cmd}, "cwd": str(project)}, project)


@pytest.fixture()
def bare_repo(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    return tmp_path


@pytest.mark.parametrize("cmd", [
    "git push", "git push origin main", "git -C . push --force", "ls && git push",
    "git add docs/inputs/x.md", "git add -f .private/denylist.txt", "git add --force review-archives/a.zip",
    "git add -A docs/inputs",
    "rm -rf /", "rm -rf /*", "rm -fr .", "rm -rf ..", f"rm -rf {ROOT}", "rm -r -f /",
    "cat .private/denylist.txt", "head -5 .private/denylist.txt", "grep x .private/denylist.txt | cat",
])
def test_guard_bash_blocks(cmd):
    r = bash(cmd)
    assert r.returncode == 2, (cmd, r.stderr)
    assert "BLOCKED" in r.stderr


@pytest.mark.parametrize("cmd", [
    "git status", "git add tools/kb/cli.py", "git add .", "git add -A", "git commit -m x", "git diff --stat",
    "rm -rf /tmp/some-build-dir", "rm file.txt", "ls .private/denylist.txt", "git check-ignore -v .private/denylist.txt",
    "python -m pytest", "echo push",
])
def test_guard_bash_allows(cmd):
    r = bash(cmd)
    assert r.returncode == 0, (cmd, r.stderr)


def test_git_add_all_blocked_when_private_not_ignored(bare_repo):
    for cmd in ("git add -A", "git add .", "git add --all"):
        assert bash(cmd, bare_repo).returncode == 2
    assert bash("git add README.md", bare_repo).returncode == 0


def test_guard_bash_ignores_garbage_and_other_tools():
    env = dict(os.environ, CLAUDE_PROJECT_DIR=str(ROOT))
    r = subprocess.run([sys.executable, str(HOOKS / "guard_bash.py")], input="not json", capture_output=True, text=True, env=env)
    assert r.returncode == 0
    assert run("guard_bash.py", {"tool_name": "Read", "tool_input": {"file_path": "x"}}).returncode == 0


@pytest.mark.parametrize("path", [
    "docs/inputs/secret.md", str(ROOT / "docs/inputs/a/b.txt"), ".private/denylist.txt",
    str(ROOT / ".private/x"), "review-archives/x.zip", "docs/../docs/inputs/x.md", "content/.private/x",
])
def test_guard_paths_blocks(path):
    r = run("guard_paths.py", {"tool_name": "Write", "tool_input": {"file_path": path}, "cwd": str(ROOT)})
    assert r.returncode == 2 and "BLOCKED" in r.stderr


@pytest.mark.parametrize("path", ["docs/DEVOPS.md", str(ROOT / "tools/kb/cli.py"), "content/m01-python-fundamentals/x.md",
                                  "docs/phase1/inputs-notes.md"])
def test_guard_paths_allows(path):
    r = run("guard_paths.py", {"tool_name": "Edit", "tool_input": {"file_path": path}, "cwd": str(ROOT)})
    assert r.returncode == 0, r.stderr


def test_post_edit_clean_file_passes(tmp_path):
    f = tmp_path / "ok.md"
    f.write_text("hello\n")
    assert run("post_edit_check.py", {"tool_input": {"file_path": str(f)}}, tmp_path).returncode == 0


def test_post_edit_reports_secret(tmp_path):
    f = tmp_path / "leak.md"
    f.write_text("key = AKIA" + "ABCDEFGHIJKLMNOP\n")  # split so this file itself is not a finding
    r = run("post_edit_check.py", {"tool_input": {"file_path": str(f)}}, tmp_path)
    assert r.returncode == 2 and "secret" in r.stderr.lower()


def test_post_edit_ignores_unrelated_and_missing(tmp_path):
    assert run("post_edit_check.py", {"tool_input": {"file_path": str(tmp_path / "nope.md")}}, tmp_path).returncode == 0
    assert run("post_edit_check.py", {"tool_input": {}}, tmp_path).returncode == 0
    assert run("post_edit_check.py", {"tool_input": {"file_path": "/etc/hostname"}}, tmp_path).returncode == 0


def test_post_edit_real_manifest_passes():
    r = run("post_edit_check.py", {"tool_input": {"file_path": str(ROOT / "curriculum/manifest.yaml")}})
    assert r.returncode == 0, r.stderr


def test_stop_gate_warns_but_never_blocks(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "content").mkdir()
    handoff = tmp_path / "docs" / "CONTEXT_HANDOFF.md"
    handoff.write_text("h")
    old = time.time() - 1000
    os.utime(handoff, (old, old))
    (tmp_path / "content" / "new.md").write_text("x")
    r = run("stop_gate.py", {"hook_event_name": "Stop"}, tmp_path)
    assert r.returncode == 0 and "CONTEXT_HANDOFF" in r.stderr
    now = time.time() + 100
    os.utime(handoff, (now, now))
    r = run("stop_gate.py", {"hook_event_name": "Stop"}, tmp_path)
    assert r.returncode == 0 and r.stderr == ""


def test_settings_json_wires_all_hooks():
    s = json.loads((ROOT / ".claude/settings.json").read_text())["hooks"]
    cmds = json.dumps(s)
    for name in ("guard_bash", "guard_paths", "post_edit_check", "stop_gate"):
        assert name in cmds and (HOOKS / f"{name}.py").exists()
    assert s["PreToolUse"][0]["matcher"] == "Bash" and "$CLAUDE_PROJECT_DIR" in cmds


def test_workflows_parse_and_are_safe():
    wf = sorted((ROOT / ".github/workflows").glob("*.yml"))
    assert {p.name for p in wf} >= {"validate.yml", "scheduled-full.yml", "deploy-pages.yml", "security.yml"}
    for p in wf:
        doc = yaml.safe_load(p.read_text())
        assert "permissions" in doc, p.name
        assert all("timeout-minutes" in j for j in doc["jobs"].values()), p.name
        assert "persist-credentials: false" in p.read_text() or "checkout" not in p.read_text(), p.name
    dep = yaml.safe_load((ROOT / ".github/workflows/deploy-pages.yml").read_text())
    assert list(dep[True] if True in dep else dep["on"]) == ["workflow_dispatch"]
    for j in dep["jobs"].values():
        assert j["if"] == "${{ github.ref == 'refs/heads/main' }}"
    assert dep["jobs"]["deploy"]["environment"]["name"] == "github-pages"
    yaml.safe_load((ROOT / ".github/dependabot.yml").read_text())
