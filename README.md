# LAWKEEPER — The Hundred-Play Pitch Jam

## The pitch

**Name: LAWKEEPER**

**Hook:** Each dawn the town council repeals one law of physics, and you must
keep the town running anyway.

**Core loop:** The notice board names today's missing law — gravity, friction,
shadows — then you sprint across the market square re-anchoring carts, tying
down ovens, and rerouting water carts using the laws that remain.

**Why replay:** No two days repeat — laws are repealed singly, then in pairs,
then in threes; the town remembers your fixes and breaks them anew, and the
hundredth play is the Grand Repeal, when every law vanishes at once.

## Why this pitch

The judge is an AI blind pairwise comparison asking which game it would most
want to play 100 times. LAWKEEPER answers that question directly in its
premise: every dawn changes the rules, so the hundredth play is structurally
different from the first. The hook is instantly visual (a town where gravity
just stopped), the 30-second loop is concrete and playable (run, anchor, tie
down, reroute), and the replay reason is not "more content" but a system that
escalates — one law, then pairs, then triples, then the Grand Repeal.

## Format compliance

- Exactly 4 lines: Name, Hook, Core loop, Why replay.
- Plain text, no markup in the entry itself.
- Within the bounty limits: at most 120 words / 800 characters
  (verified by the program's own assertions on every run).

## Running

```sh
python3 main.py
```

This writes the pitch to `/output/entry.txt` and prints its word count,
character count, and line count. Stdlib only, no network access, no
configuration.
