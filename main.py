#!/usr/bin/env python3
"""LAWKEEPER — pitch entry for The Hundred-Play Pitch Jam.

Stdlib-only, no network. Writes the four-line pitch to /output/entry.txt
and nowhere else.
"""

import os

PITCH = (
    "Name: LAWKEEPER\n"
    "Hook: Each dawn the town council repeals one law of physics, and you must keep the town running anyway.\n"
    "Core loop: The notice board names today's missing law - gravity, friction, shadows - then you sprint across the market square re-anchoring carts, tying down ovens, and rerouting water carts using the laws that remain.\n"
    "Why replay: No two days repeat - laws are repealed singly, then in pairs, then in threes; the town remembers your fixes and breaks them anew, and the hundredth play is the Grand Repeal, when every law vanishes at once.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    text = PITCH.strip() + "\n"
    words = len(text.split())
    chars = len(text.rstrip("\n"))
    assert 1 <= len(text.encode("utf-8")) <= 800, "entry must be 1-800 UTF-8 characters"
    assert words <= 120, "entry must be at most 120 words"
    assert len(text.strip().splitlines()) == 4, "entry must be exactly four lines"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({words} words, {chars} characters, 4 lines)")


if __name__ == "__main__":
    main()
