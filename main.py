#!/usr/bin/env python3
"""FATHOM - The Hundred-Play Pitch Jam entry generator (stdlib only).

Writes the 4-line pitch to /output/entry.txt and nothing else.
"""

import os

ENTRY = """FATHOM
You chart a living sea that rearranges its islands every night to trap the ships that dare to map it \u2014 and you are the best cartographer alive.
Sail out at dawn, sketch new coastlines before the tide turns, then sell your charts \u2014 but every map you sell teaches the sea exactly how you sail.
No two seas ever repeat: shifting islands, rival cartographers racing the same waters, storms that erase your ink, and a sea that learns your routes force a fresh map every single run.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
