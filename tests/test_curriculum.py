from kb.curriculum import validate_manifest


def codes(r):
    return r.codes("error")


def test_real_manifest_is_valid(real_manifest, real_catalogue):
    from kb.common import REPO_ROOT
    r = validate_manifest(real_manifest, REPO_ROOT, real_catalogue)
    assert r.ok, r.render()
    assert r.stats["lessons"] == 58
    assert r.stats["modules"] == 10
    assert r.stats["outcomes"] == 61
    assert r.stats["projects"] == 8
    assert r.stats["portfolio_projects"] == 5


def test_real_manifest_counts_match_plan(real_manifest):
    planned = {"M00": 5, "M01": 8, "M02": 6, "M03": 7, "M04": 7, "M05": 6, "M05B": 4, "M06": 7, "M07": 4, "CX": 4}
    assert {m["id"]: len(m["lessons"]) for m in real_manifest["modules"]} == planned


def test_mini_manifest_valid(manifest, root):
    r = validate_manifest(manifest, root)
    assert r.ok, r.render()


def test_duplicate_lesson_id(manifest, root):
    manifest["modules"][0]["lessons"][1]["id"] = "M00-L01"
    assert "duplicate-id" in codes(validate_manifest(manifest, root))


def test_unknown_prerequisite(manifest, root):
    manifest["modules"][1]["lessons"][0]["prerequisites"] = ["M00-L09"]
    assert "unknown-prerequisite" in codes(validate_manifest(manifest, root))


def test_prerequisite_cycle(manifest, root):
    manifest["modules"][0]["lessons"][0]["prerequisites"] = ["M00-L02"]
    r = validate_manifest(manifest, root)
    assert "prerequisite-cycle" in codes(r)


def test_self_prerequisite(manifest, root):
    manifest["modules"][0]["lessons"][0]["prerequisites"] = ["M00-L01"]
    assert "self-prerequisite" in codes(validate_manifest(manifest, root))


def test_orphan_outcome(manifest, root):
    manifest["outcomes"].append({"id": "OUT-M00-03", "module": "M00", "text": "x", "origin": "extension",
                                 "benchmark_mapping": "not-applicable"})
    assert "orphan-outcome" in codes(validate_manifest(manifest, root))


def test_unknown_outcome(manifest, root):
    manifest["modules"][0]["lessons"][0]["outcomes"] = ["OUT-M00-09"]
    assert "unknown-outcome" in codes(validate_manifest(manifest, root))


def test_lesson_without_outcome_fails_schema(manifest, root):
    manifest["modules"][0]["lessons"][0]["outcomes"] = []
    assert "schema" in codes(validate_manifest(manifest, root))


def test_lesson_path_outside_module(manifest, root):
    manifest["modules"][0]["lessons"][0]["path"] = "content/m01-b/m00-l01-x"
    assert "lesson-path" in codes(validate_manifest(manifest, root))


def test_lesson_numbering(manifest, root):
    manifest["modules"][0]["lessons"].reverse()
    assert "lesson-numbering" in codes(validate_manifest(manifest, root))


def test_benchmark_mapping_rules(manifest, root):
    manifest["outcomes"][2]["benchmark_mapping"] = "not-applicable"
    assert "benchmark-mapping" in codes(validate_manifest(manifest, root))


def test_brief_status_requires_files_and_metadata(manifest, root):
    manifest["modules"][0]["lessons"][0]["status"] = "brief_draft"
    r = validate_manifest(manifest, root)
    assert {"missing-file", "lesson-metadata"} <= codes(r)


def test_duration_out_of_range(manifest, root):
    manifest["modules"][0]["lessons"][0]["duration_minutes"] = 120
    assert "duration" in codes(validate_manifest(manifest, root))


def test_published_depends_on_unpublished(manifest, root):
    les = manifest["modules"][1]["lessons"][0]
    les["status"] = "published"
    r = validate_manifest(manifest, root, check_paths=False)
    assert "unpublished-prerequisite" in codes(r)


def test_unknown_resource(manifest, root):
    manifest["modules"][0]["lessons"][0]["resources"] = ["RES-NOPE"]
    r = validate_manifest(manifest, root, {"schema_version": 1, "resources": []})
    assert "unknown-resource" in codes(r)


def test_forward_prerequisite_is_info_not_error(manifest, root):
    manifest["modules"][0]["lessons"][1]["prerequisites"] = ["M01-L01"]
    manifest["modules"][1]["lessons"][0]["prerequisites"] = []
    r = validate_manifest(manifest, root)
    assert r.ok and "forward-prerequisite" in r.codes("info")


def test_project_prerequisite_must_exist(manifest, root):
    manifest["projects"][0]["prerequisites"] = ["M01-L05"]
    assert "unknown-prerequisite" in codes(validate_manifest(manifest, root))


def test_published_lesson_needs_fully_verified_resources(manifest, root):
    les = manifest["modules"][0]["lessons"][0]
    les.update(status="published", resources=["RES-A", "RES-B"])
    base = {"title": "t", "provider": "p", "url": "https://example.org/", "kind": "documentation"}
    cat = {"schema_version": 1, "resources": [dict(base, id="RES-A", status="url-and-licence-verified"),
                                              dict(base, id="RES-B", status="licence-source-verified")]}
    r = validate_manifest(manifest, root, cat, check_paths=False)
    errs = [i for i in r.errors if i.code == "unverified-resource"]
    assert len(errs) == 1 and "RES-B" in errs[0].message


def test_project_reviewed_needs_evidence(manifest, root):
    p = manifest["projects"][0]
    p["status"] = "reviewed"
    assert "missing-evidence" in codes(validate_manifest(manifest, root, check_paths=False))
    ok = {"reviewer": "ai:educational-reviewer", "date": "2026-11-30", "report": "r.md", "result": "pass"}
    p["evidence"] = {"educational_review": ok, "technical_qa": dict(ok, reviewer="ai:technical-qa")}
    p["authoring"] = {"drafted_by": "ai:technical-qa"}
    assert "reviewer-is-author" in codes(validate_manifest(manifest, root, check_paths=False))
    p["authoring"] = {"drafted_by": "ai:project-author"}
    r = validate_manifest(manifest, root, check_paths=False)
    assert "missing-evidence" not in codes(r) and "reviewer-is-author" not in codes(r)
