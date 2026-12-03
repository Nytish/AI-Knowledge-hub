import yaml

from kb.common import REPO_ROOT
from kb.lessons import validate_brief, validate_exercises, validate_lesson_md, validate_quiz

CAT = {"schema_version": 1, "resources": [
    {"id": "RES-TEST-A", "url": "https://example.org/a", "status": "url-and-licence-verified"},
    {"id": "RES-TEST-B", "url": "https://example.org/b", "status": "url-and-licence-verified"}]}
LESSON = {"id": "M00-L01", "title": "Lesson 1", "status": "brief_draft", "outcomes": ["OUT-M00-01"],
          "prerequisites": [], "recommended": [], "duration_minutes": 50, "difficulty": "beginner",
          "resources": ["RES-TEST-A", "RES-TEST-B"]}


def test_fixture_brief_valid(sample_lesson):
    r = validate_brief(sample_lesson / "brief.md", LESSON, CAT)
    assert r.ok, r.render()


def test_brief_missing_section(sample_lesson):
    p = sample_lesson / "brief.md"
    p.write_text(p.read_text().replace("## Quiz plan", "## Something else"))
    assert "missing-section" in validate_brief(p).codes("error")


def test_brief_manifest_mismatch(sample_lesson):
    les = dict(LESSON, duration_minutes=60)
    assert "brief-manifest-mismatch" in validate_brief(sample_lesson / "brief.md", les).codes("error")


def test_brief_objectives_must_be_three(sample_lesson):
    p = sample_lesson / "brief.md"
    p.write_text(p.read_text().replace('  - "You will be able to build a label."\n', "", 1))
    assert "schema" in validate_brief(p).codes("error")


def test_approved_brief_needs_verified_resources(sample_lesson):
    p = sample_lesson / "brief.md"
    p.write_text(p.read_text().replace("brief_status: draft", "brief_status: approved")
                 .replace("approval: {approved_by: null, approved_on: null}",
                          "approval: {approved_by: project-owner, approved_on: '2026-11-20'}"))
    cat = {"resources": [dict(CAT["resources"][0], status="unverified"), CAT["resources"][1]]}
    les = dict(LESSON, status="brief_approved")
    r = validate_brief(p, les, cat)
    assert "unverified-resource" in r.codes("error")


def test_brief_approval_fields_consistent(sample_lesson):
    p = sample_lesson / "brief.md"
    p.write_text(p.read_text().replace("brief_status: draft", "brief_status: approved"))
    assert "brief-approval" in validate_brief(p).codes("error")


def test_real_pilot_brief_valid(real_manifest, real_catalogue):
    les = next(l for m in real_manifest["modules"] for l in m["lessons"] if l["id"] == "M01-L01")
    r = validate_brief(REPO_ROOT / les["path"] / "brief.md", les, real_catalogue)
    assert r.ok, r.render()


def test_fixture_lesson_valid(sample_lesson):
    les = dict(LESSON, status="drafted")
    r = validate_lesson_md(sample_lesson / "lesson.md", les, CAT)
    assert r.ok, r.render()


def test_lesson_image_needs_alt(sample_lesson):
    p = sample_lesson / "lesson.md"
    p.write_text(p.read_text().replace("![A plus sign joining two boxes]", "![]"))
    assert "image-alt" in validate_lesson_md(p).codes("error")


def test_lesson_mistake_count(sample_lesson):
    p = sample_lesson / "lesson.md"
    p.write_text(p.read_text().replace("### Mistake three\nFix three.\n", ""))
    assert "mistake-count" in validate_lesson_md(p).codes("error")


def test_lesson_placeholder_rejected(sample_lesson):
    p = sample_lesson / "lesson.md"
    p.write_text(p.read_text().replace("Fixture goals.", "TODO write goals"))
    assert "placeholder" in validate_lesson_md(p).codes("error")


def test_lesson_resource_must_be_linked(sample_lesson):
    p = sample_lesson / "lesson.md"
    p.write_text(p.read_text().replace("https://example.org/b", "https://example.org/other"))
    assert "resource-link" in validate_lesson_md(p, None, CAT).codes("error")


def test_lesson_heading_skip(sample_lesson):
    p = sample_lesson / "lesson.md"
    p.write_text(p.read_text().replace("## Why it matters\nFixture.", "## Why it matters\n#### Deep\nFixture."))
    assert "heading-skip" in validate_lesson_md(p).codes("error")


def test_lesson_missing_image_file(sample_lesson):
    (sample_lesson / "plus.svg").unlink()
    assert "image-missing" in validate_lesson_md(sample_lesson / "lesson.md").codes("error")


def test_quiz_valid(sample_lesson):
    r = validate_quiz(sample_lesson / "quiz.yaml", "M00-L01")
    assert r.ok, r.render()


def test_quiz_predict_output_is_executed(sample_lesson):
    p = sample_lesson / "quiz.yaml"
    p.write_text(p.read_text().replace('answer: "5"', 'answer: "6"'))
    assert "quiz-answer-wrong" in validate_quiz(p).codes("error")


def test_quiz_needs_five_questions(sample_lesson):
    p = sample_lesson / "quiz.yaml"
    d = yaml.safe_load(p.read_text())
    d["questions"].pop()
    p.write_text(yaml.safe_dump(d))
    assert "schema" in validate_quiz(p).codes("error")


def test_quiz_answer_index_range(sample_lesson):
    p = sample_lesson / "quiz.yaml"
    p.write_text(p.read_text().replace('options: ["4", "5"], answer: 1', 'options: ["4", "5"], answer: 2'))
    assert "quiz-answer" in validate_quiz(p).codes("error")


def test_exercises_valid_and_levels(sample_lesson):
    p = sample_lesson / "exercises.yaml"
    assert validate_exercises(p, "M00-L01").ok
    p.write_text(p.read_text().replace("level: challenge", "level: practice"))
    assert "exercise-levels" in validate_exercises(p).codes("error")


def test_exercise_solution_syntax(sample_lesson):
    p = sample_lesson / "exercises.yaml"
    p.write_text(p.read_text().replace('solution: "total = 2 + 3"', 'solution: "total = = 5"'))
    assert "solution-syntax" in validate_exercises(p).codes("error")


def test_lesson_objectives_must_match_brief(sample_lesson):
    p = sample_lesson / "lesson.md"
    p.write_text(p.read_text().replace("You will be able to double a number.", "You will be able to triple a number."))
    assert "objectives-mismatch" in validate_lesson_md(p).codes("error")


def test_quiz_objective_coverage_is_error(sample_lesson):
    p = sample_lesson / "quiz.yaml"
    p.write_text(p.read_text().replace("objective: 3}", "objective: 2}"))
    assert "quiz-objective" in validate_quiz(p).codes("error")


def test_no_exec_mode_skips_quiz_code(sample_lesson, monkeypatch):
    monkeypatch.setenv("KB_NO_EXEC", "1")
    p = sample_lesson / "quiz.yaml"
    p.write_text(p.read_text().replace('answer: "5"', 'answer: "6"'))
    r = validate_quiz(p)
    assert r.ok and "quiz-not-executed" in r.codes("warning")


def test_broken_front_matter_reported_not_crash(sample_lesson):
    p = sample_lesson / "brief.md"
    p.write_text(p.read_text().replace("lesson_id: M00-L01", "lesson_id: [unclosed"))
    assert "front-matter" in validate_brief(p).codes("error")


def test_front_matter_error_exposes_parser_message(tmp_path):
    from kb.common import front_matter_error
    from kb.lessons import validate_brief
    text = "---\nid: M00-L01\ntitle: [unclosed\n---\nbody\n"
    err = front_matter_error(text)
    assert err and err.startswith("line ")
    assert front_matter_error("---\na: 1\n---\nx\n") is None and front_matter_error("no fm") is None
    p = tmp_path / "brief.md"
    p.write_text(text)
    r = validate_brief(p)
    assert any(i.code == "front-matter" and "line " in i.message for i in r.errors)


def test_licence_only_resource_blocks_brief_approval(sample_lesson):
    """C2: a licence-source-verified resource (live page never fetched) is not enough to approve a brief."""
    p = sample_lesson / "brief.md"
    p.write_text(p.read_text().replace("brief_status: draft", "brief_status: approved")
                 .replace("approval: {approved_by: null, approved_on: null}",
                          "approval: {approved_by: project-owner, approved_on: '2026-11-20'}"))
    cat = {"resources": [dict(CAT["resources"][0], status="licence-source-verified"), CAT["resources"][1]]}
    r = validate_brief(p, dict(LESSON, status="brief_approved"), cat)
    assert "unverified-resource" in r.codes("error")
    r = validate_brief(p, dict(LESSON, status="brief_approved"), CAT)
    assert "unverified-resource" not in r.codes("error")


def test_lesson_cannot_cite_licence_only_resource(sample_lesson):
    cat = {"resources": [dict(CAT["resources"][0], status="licence-source-verified"), CAT["resources"][1]]}
    r = validate_lesson_md(sample_lesson / "lesson.md", None, cat)
    assert [i for i in r.errors if i.code == "unverified-resource" and "RES-TEST-A" in i.message]


def test_how_to_follow_section_is_recognised(sample_lesson):
    p = sample_lesson / "lesson.md"
    p.write_text(p.read_text().replace("## Learning goals", "## How to follow this lesson\nRead, or run in your browser.\n\n## Learning goals"))
    r = validate_lesson_md(p)
    assert "extra-section" not in r.codes("warning") and "section-order" not in r.codes("error")



def test_code_examples_may_contain_todo_and_images(sample_lesson):
    p = sample_lesson / "lesson.md"
    p.write_text(p.read_text().replace("## Why it matters\nFixture.",
        "## Why it matters\n```markdown\n# demo\nTODO\n![chart](missing.png)\n```\nFixture."))
    r = validate_lesson_md(p)
    assert not ({"placeholder", "image-missing"} & r.codes("error")), r.render()
    p.write_text(p.read_text().replace("Fixture.\n\n## Intuition", "TODO outside code\n\n## Intuition", 1))
    assert "placeholder" in validate_lesson_md(p).codes("error")
