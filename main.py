#!/usr/bin/env python3
"""CREASE — The Hundred-Play Pitch Jam (make.fun entry).

Writes exactly four lines to /output/entry.txt: one pitch for an
original game idea — a tactics game where the battlefield is a sheet
of paper and your only move is folding it.

The four lines, in order: Name, Hook (one sentence on why it is
fun), Core loop (what the player does in the first 30 seconds),
Why replay (what makes every run different and pulls you back).

Deterministic, no network calls, no input files. The pitch is a
constant in this file, so every run produces byte-identical output.
"""

import os

PITCH = (
    "CREASE\n"
    "The battlefield is a sheet of paper, and your only move is folding it \u2014 "
    "every crease rewrites who stands next to whom, so a losing army becomes "
    "a winning one with a single fold.\n"
    "In the first thirty seconds you study a printed valley, pinch one corner, "
    "and fold your lone archer across the map to land beside the enemy general "
    "before his guards can turn.\n"
    "Each run prints a new valley, deals you a different fold budget, a paper grain that decides which folds hold, and a rival "
    "general with their own folding habit, and every crease you make stays torn "
    "into the next map until the paper \u2014 and your campaign \u2014 runs out."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validation gate: the bounty requires exactly four lines,
    # within 120 words or 800 characters, plain text.
    lines = PITCH.split("\n")
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert all(line.strip() for line in lines), "no line may be blank"
    assert len(PITCH.split()) <= 120, (
        f"pitch is {len(PITCH.split())} words, must be at most 120"
    )
    assert len(PITCH) <= 800, (
        f"pitch is {len(PITCH)} chars, must be at most 800"
    )
    # The hook (line 2) must be exactly one sentence.
    assert lines[1].count(".") == 1 and lines[1].rstrip().endswith("."), (
        "hook must be one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")
    # The file itself is made world-readable for the grader.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
