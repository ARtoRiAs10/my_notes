#!/usr/bin/env python3
"""Mock-interview runner: quizzes you from ../INTERVIEW_QUESTIONS.md.

Usage:  python3 quiz.py [--count 10] [--seed 42]
Answer out loud, press Enter to reveal, then mark y/n. At the end you get
your score, average time/question, and the list to revise. Stdlib only.
"""
import argparse, random, re, sys, time
from pathlib import Path

def parse_interview(path):
    text = Path(path).read_text()
    parts = re.split(r"^### Q\d+\. ", text, flags=re.M)[1:]
    qs = []
    for p in parts:
        q = p.splitlines()[0].strip()
        m = re.search(r"\*\*Answer:\*\*\s*(.*?)(?=\n\*\*Revision tip:\*\*|\n## |\Z)", p, re.S)
        ans = " ".join(m.group(1).split()) if m else ""
        qs.append((q, ans))
    return qs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=10)
    ap.add_argument("--seed", type=int, default=None)
    args = ap.parse_args()
    here = Path(__file__).resolve().parent
    qs = parse_interview(here / "INTERVIEW_QUESTIONS.md")
    random.Random(args.seed).shuffle(qs)
    qs = qs[: args.count]
    misses, times = [], []
    for i, (q, a) in enumerate(qs, 1):
        print(f"\n[{i}/{len(qs)}] {q}")
        t0 = time.time(); input("  (answer aloud, then Enter to reveal) ")
        print(f"  ANSWER: {a[:400]}")
        times.append(time.time() - t0)
        if input("  Did you get it? [y/n] ").strip().lower() != "y":
            misses.append(q)
    print(f"\nScore: {len(qs)-len(misses)}/{len(qs)}  avg {sum(times)/max(len(times),1):.1f}s/question")
    if misses:
        print("Revise these:"); [print(" -", m) for m in misses]

if __name__ == "__main__":
    main()
