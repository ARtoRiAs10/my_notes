"""Curriculum coverage validator (TDD/BDD).

Given a practice repo, When pytest runs, Then every lesson in
curriculum.json has a detailed doc (subtopics, code, assignment,
real-world scenario), a non-empty code file, and the repo root carries
README, LICENSE (GPL-3.0) and CI. These tests are the contract every
lesson in every practice repo must satisfy.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "curriculum.json").read_text())


def test_curriculum_nonempty():
    assert len(DATA["topics"]) >= 8, "practice repo must cover its core topics in depth"


def test_every_lesson_complete():
    for t in DATA["topics"]:
        d = ROOT / "lessons" / t["folder"]
        readme = d / "README.md"
        assert readme.is_file(), f"missing lesson doc: {t['folder']}"
        text = readme.read_text()
        for section in ("Subtopics", "Code example", "Practice assignment", "Real-world"):
            assert section in text, f"{t['folder']}: missing section {section}"
        assert t["code"] and (d / t["code"]).is_file(), f"{t['folder']}: missing code file"
        assert (d / t["code"]).stat().st_size > 20, f"{t['folder']}: code file too small"


def test_root_files():
    for name in ("README.md", "LICENSE"):
        assert (ROOT / name).is_file(), f"missing {name}"
    assert "GNU GENERAL PUBLIC LICENSE" in (ROOT / "LICENSE").read_text()[:2000]
    assert (ROOT / ".github/workflows/ci.yml").is_file(), "missing CI workflow"


def test_readme_indexes_every_topic():
    readme = (ROOT / "README.md").read_text()
    for t in DATA["topics"]:
        assert t["title"] in readme, f"README does not index topic: {t['title']}"
