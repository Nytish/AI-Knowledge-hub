import subprocess

import pytest

from conftest import git_init
from kb.common import Report
from kb.security import privacy_check, scan_secrets, scan_text

# Fake credentials are assembled at runtime so no key-shaped string is stored in the repository.
FAKES = {
    "aws-access-key": "AKIA" + "Z" * 16,
    "github-token": "ghp_" + "a1" * 18,
    "huggingface-token": "hf_" + "b2" * 16,
    "private-key-block": "-----BEGIN " + "PRIVATE KEY-----",
    "hardcoded-credential": "api_key = '" + "q9" * 10 + "'",
}


@pytest.mark.parametrize("name,text", FAKES.items())
def test_secret_patterns(name, text):
    r = Report()
    scan_text(text, "x", r)
    assert "secret" in r.codes("error")
    assert text not in r.render()  # the value itself is never printed


@pytest.mark.parametrize("text", ["api_key = 'YOUR_KEY_HERE_PLEASE_123'", "token = getpass('Token: ')",
                                  "key = userdata.get('GROQ_API_KEY')"])
def test_placeholders_not_flagged(text):
    r = Report()
    scan_text(text, "x", r)
    assert r.ok


def test_repository_has_no_secrets():
    from kb.common import REPO_ROOT
    r = scan_secrets(REPO_ROOT)
    assert r.ok, r.render()


def _repo(tmp_path):
    git_init(tmp_path)
    (tmp_path / ".gitignore").write_text("docs/inputs/\n.private/\n")
    (tmp_path / "docs" / "inputs").mkdir(parents=True)
    (tmp_path / "docs" / "inputs" / "PLAN.md").write_text("private plan")
    (tmp_path / "README.md").write_text("Public readme by the Project Owner.\n")
    return tmp_path


def test_privacy_clean_repo(tmp_path):
    root = _repo(tmp_path)
    (root / ".private").mkdir()
    (root / ".private" / "denylist.txt").write_text("Zorblax\n")
    r = privacy_check(root)
    assert r.ok, r.render()


def test_privacy_tracked_private_file(tmp_path):
    root = _repo(tmp_path)
    subprocess.run(["git", "-C", str(root), "add", "-f", "docs/inputs/PLAN.md"], check=True)
    assert "private-tracked" in privacy_check(root).codes("error")


def test_privacy_private_path_not_ignored(tmp_path):
    root = _repo(tmp_path)
    (root / ".gitignore").write_text("")
    subprocess.run(["git", "-C", str(root), "add", "README.md"], check=True)
    assert "private-not-ignored" in privacy_check(root).codes("error")


def test_privacy_denylisted_term_not_echoed(tmp_path):
    root = _repo(tmp_path)
    (root / ".private").mkdir()
    (root / ".private" / "denylist.txt").write_text("# comment\nZorblax\n")
    (root / "notes.md").write_text("Written at Zorblax Corp.\n")
    r = privacy_check(root)
    assert "private-term" in r.codes("error")
    assert "Zorblax" not in r.render()


def test_privacy_email_detected_but_noreply_allowed(tmp_path):
    root = _repo(tmp_path)
    (root / "a.md").write_text("Contact someone" + "@" + "mail.test.org\n")
    (root / "b.md").write_text("Co-authored: 123+x@users.noreply.github.com and a@example.com\n")
    r = privacy_check(root)
    assert [i.where for i in r.errors if i.code == "email-address"] == ["a.md:1"]


@pytest.mark.parametrize("private", ["review-archives/r.md", ".private/notes.md"])
def test_privacy_other_private_paths(tmp_path, private):
    root = _repo(tmp_path)
    (root / ".gitignore").write_text("docs/inputs/\n.private/\nreview-archives/\n")
    f = root / private
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text("private")
    subprocess.run(["git", "-C", str(root), "add", "-f", private], check=True)
    assert "private-tracked" in privacy_check(root).codes("error")


@pytest.mark.parametrize("private", ["content/.private/n.md", "a/review-archives/x.md", "sub/docs/inputs/y.md"])
def test_privacy_nested_private_dirs(tmp_path, private):
    root = _repo(tmp_path)
    f = root / private
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text("private")
    subprocess.run(["git", "-C", str(root), "add", "-f", private], check=True)
    assert "private-tracked" in privacy_check(root).codes("error")


def test_svg_scanned_for_email_and_secret(tmp_path):
    root = _repo(tmp_path)
    (root / "content").mkdir()
    (root / "content" / "x.svg").write_text("<svg><text>Mail someone" + "@" + "mail.test.org</text></svg>\n")
    subprocess.run(["git", "-C", str(root), "add", "content/x.svg"], check=True)
    assert "email-address" in privacy_check(root).codes("error")
    (root / "content" / "x.svg").write_text("<svg><!-- " + FAKES["aws-access-key"] + " --></svg>\n")
    assert "secret" in scan_secrets(root).codes("error")


def test_third_party_licence_email_allowed_elsewhere_not(tmp_path):
    root = _repo(tmp_path)
    (root / "site" / "assets" / "vendor").mkdir(parents=True)
    (root / "site" / "assets" / "vendor" / "lib-LICENSE.txt").write_text("Copyright (c) A Person <a" + "@" + "mail.test.org>\n")
    (root / "notes.md").write_text("reach me at a" + "@" + "mail.test.org\n")
    r = privacy_check(root)
    assert [i.where for i in r.errors if i.code == "email-address"] == ["notes.md:1"]
