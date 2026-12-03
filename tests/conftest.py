"""Shared fixtures. Tests never touch docs/inputs/ and build throwaway repos under tmp_path."""
from __future__ import annotations

import copy
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).parent / "fixtures"


def mini_manifest() -> dict:
    """Two modules, three lessons, outcomes and one project: small enough to reason about in tests."""
    def lesson(i, mod, mdir, outs, pre=()):
        return {"id": f"{mod}-L{i:02d}", "title": f"Lesson {i}", "status": "proposed",
                "path": f"content/{mdir}/{mod.lower()}-l{i:02d}-lesson-{i}", "outcomes": list(outs),
                "prerequisites": list(pre), "recommended": [], "difficulty": None, "duration_minutes": None,
                "resources": []}
    return {
        "schema_version": 1, "project": "test",
        "benchmark": {"description": "d", "mapping_status": "unverified", "affiliation": "none"},
        "lesson_rules": {"duration_minutes": {"min": 45, "max": 90}, "objectives": 3, "quiz_questions": 5,
                         "mistakes": {"min": 3, "max": 5}, "resources": {"min": 2, "max": 3},
                         "beta_completions_required": 1},
        "modules": [
            {"id": "M00", "order": 0, "title": "A", "origin": "new", "summary": "s", "path": "content/m00-a",
             "status": "proposed", "assessment": {"pre_post_quiz_questions": 10, "status": "planned"},
             "lessons": [lesson(1, "M00", "m00-a", ["OUT-M00-01"]), lesson(2, "M00", "m00-a", ["OUT-M00-02"], ["M00-L01"])]},
            {"id": "M01", "order": 1, "title": "B", "origin": "benchmark", "summary": "s", "path": "content/m01-b",
             "status": "proposed", "assessment": {"pre_post_quiz_questions": 10, "status": "planned"},
             "lessons": [lesson(1, "M01", "m01-b", ["OUT-M01-01"], ["M00-L02"])]},
        ],
        "projects": [{"id": "PRJ-M01", "module": "M01", "title": "P", "tier": "guided",
                      "prerequisites": ["M01-L01"], "public_demo": "optional", "status": "proposed"}],
        "outcomes": [
            {"id": "OUT-M00-01", "module": "M00", "text": "a", "origin": "extension", "benchmark_mapping": "not-applicable"},
            {"id": "OUT-M00-02", "module": "M00", "text": "b", "origin": "extension", "benchmark_mapping": "not-applicable"},
            {"id": "OUT-M01-01", "module": "M01", "text": "c", "origin": "benchmark", "benchmark_mapping": "unverified"},
        ],
    }


@pytest.fixture
def manifest():
    return copy.deepcopy(mini_manifest())


@pytest.fixture
def root(tmp_path):
    return tmp_path


@pytest.fixture
def real_manifest():
    return yaml.safe_load((ROOT / "curriculum" / "manifest.yaml").read_text())


@pytest.fixture
def real_catalogue():
    return yaml.safe_load((ROOT / "resources" / "catalogue.yaml").read_text())


@pytest.fixture
def sample_lesson(tmp_path):
    """A copy of the toy fixture lesson (not real course content) in a scratch directory."""
    d = tmp_path / "content" / "m00-a" / "m00-l01-lesson-1"
    shutil.copytree(FIXTURES / "sample-lesson", d)
    return d


def kernel_available() -> bool:
    try:
        from jupyter_client.kernelspec import KernelSpecManager
        return "python3" in KernelSpecManager().find_kernel_specs() or __import__("ipykernel") is not None
    except Exception:
        return False


needs_kernel = pytest.mark.skipif(not kernel_available(), reason="no python3 Jupyter kernel available")


def git_init(path: Path) -> None:
    subprocess.run(["git", "init", "-q", str(path)], check=True)
