import pytest

from kb.common import Report
from kb.curriculum import validate_manifest
from kb.status import check_transition, compare_manifests, evidence_issues, lesson_hash

RULES = {"resources": {"min": 2, "max": 3}, "beta_completions_required": 1}


@pytest.mark.parametrize("old,new,ok", [
    ("proposed", "brief_draft", True),
    ("brief_draft", "brief_approved", True),
    ("proposed", "drafted", False),
    ("drafted", "qa_passed", False),
    ("qa_passed", "drafted", True),
    ("drafted", "needs_changes", True),
    ("brief_draft", "needs_changes", False),
    ("needs_changes", "drafted", True),
    ("needs_changes", "published", False),
    ("beta_completed", "published", True),
])
def test_transitions(old, new, ok):
    assert (check_transition(old, new) is None) is ok


def _drafted_lesson(sample_lesson, root, status):
    return {"id": "M00-L01", "status": status, "path": str(sample_lesson.relative_to(root)),
            "difficulty": "beginner", "duration_minutes": 50, "resources": ["RES-TEST-A", "RES-TEST-B"],
            "authoring": {"drafted_by": "ai:lesson-writer"}, "evidence": {
                "brief": {"approved_by": "project-owner", "approved_on": "2026-11-20"},
                "automated_checks": {"date": "2026-11-20", "result": "pass", "command": "make validate"},
                "educational_review": {"reviewer": "ai:educational-reviewer", "date": "2026-11-20", "report": "r", "result": "pass"},
                "technical_qa": {"reviewer": "ai:qa", "date": "2026-11-20", "report": "r", "result": "pass"}}}


def test_full_evidence_chain_passes(sample_lesson, root):
    les = _drafted_lesson(sample_lesson, root, "qa_passed")
    r = Report()
    evidence_issues(les, root, RULES, r)
    assert r.ok, r.render()


def test_self_review_rejected(sample_lesson, root):
    les = _drafted_lesson(sample_lesson, root, "edu_review_passed")
    les["evidence"]["educational_review"]["reviewer"] = "ai:lesson-writer"
    r = Report()
    evidence_issues(les, root, RULES, r)
    assert "self-review" in r.codes("error")


def test_missing_evidence_rejected(sample_lesson, root):
    les = _drafted_lesson(sample_lesson, root, "checks_passed")
    del les["evidence"]["automated_checks"]
    r = Report()
    evidence_issues(les, root, RULES, r)
    assert "evidence-missing" in r.codes("error")


def test_owner_review_hash_detects_later_edits(sample_lesson, root):
    les = _drafted_lesson(sample_lesson, root, "owner_review_passed")
    les["evidence"]["owner_review"] = {"by": "project-owner", "date": "2026-11-21",
                                       "content_sha256": lesson_hash(sample_lesson)}
    r = Report()
    evidence_issues(les, root, RULES, r)
    assert r.ok, r.render()
    (sample_lesson / "lesson.md").write_text((sample_lesson / "lesson.md").read_text() + "\nedited\n")
    r = Report()
    evidence_issues(les, root, RULES, r)
    assert "stale-approval" in r.codes("error")


def test_compare_manifests_flags_skips(manifest):
    import copy
    new = copy.deepcopy(manifest)
    new["modules"][0]["lessons"][0]["status"] = "drafted"
    r = Report()
    compare_manifests(manifest, new, r)
    assert "illegal-transition" in r.codes("error")


def test_status_beyond_drafted_requires_lesson_files(manifest, root):
    les = manifest["modules"][0]["lessons"][0]
    les.update(status="drafted", difficulty="beginner", duration_minutes=50, authoring={"drafted_by": "x"},
               evidence={"brief": {"approved_by": "o", "approved_on": "2026-11-20"}}, resources=["RES-A", "RES-B"])
    (root / les["path"]).mkdir(parents=True)
    (root / les["path"] / "brief.md").write_text("x")
    r = validate_manifest(manifest, root)
    assert "missing-file" in r.codes("error")


def test_lesson_files_before_drafting_rejected(manifest, root):
    les = manifest["modules"][0]["lessons"][1]  # status proposed
    d = root / les["path"]
    d.mkdir(parents=True)
    (d / "lesson.md").write_text("early")
    assert "premature-content" in validate_manifest(manifest, root).codes("error")


def test_owner_identity_required(sample_lesson, root):
    les = _drafted_lesson(sample_lesson, root, "owner_review_passed")
    les["evidence"]["owner_review"] = {"by": "ai:qa", "date": "2026-11-21", "content_sha256": lesson_hash(sample_lesson)}
    r = Report()
    evidence_issues(les, root, RULES, r)
    assert "owner-identity" in r.codes("error")
    les["evidence"]["owner_review"]["by"] = "project-owner"
    r = Report()
    evidence_issues(les, root, RULES, r)
    assert r.ok, r.render()


def test_hash_covers_diagrams(sample_lesson):
    before = lesson_hash(sample_lesson)
    (sample_lesson / "plus.svg").write_text("<svg/>")
    assert lesson_hash(sample_lesson) != before
    after = lesson_hash(sample_lesson)
    (sample_lesson / "brief.md").write_text("brief edits do not change the lesson hash")
    assert lesson_hash(sample_lesson) == after
