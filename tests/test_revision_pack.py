"""Revision-pack contract: cheat sheet, flashcards (>=50), quiz runner."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def test_cheat_sheet_covers_topics():
    data = __import__("json").loads((ROOT / "curriculum.json").read_text())
    text = (ROOT / "CHEAT_SHEET.md").read_text()
    for t in data["topics"]:
        assert t["title"] in text


def test_flashcards_at_least_50():
    lines = [l for l in (ROOT / "flashcards.tsv").read_text().splitlines() if l.strip()]
    assert len(lines) >= 50
    assert all("\t" in l for l in lines)


def test_quiz_parses_interview_file():
    probe = ("import quiz, pathlib; qs = quiz.parse_interview(pathlib.Path('INTERVIEW_QUESTIONS.md')); "
             "assert len(qs) == 50, len(qs)")
    r = subprocess.run([sys.executable, "-c", probe], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
