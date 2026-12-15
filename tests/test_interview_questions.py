"""Interview file contract: exactly 50 questions, answers + revision aids."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TEXT = (ROOT / "INTERVIEW_QUESTIONS.md").read_text()


def test_exactly_50_questions():
    assert TEXT.count("### Q") == 50


def test_revision_sections_present():
    for section in ("Rapid-fire", "Common mistakes", "7-day revision"):
        assert section in TEXT


def test_every_question_has_answer():
    assert TEXT.count("**Answer:**") == 50
