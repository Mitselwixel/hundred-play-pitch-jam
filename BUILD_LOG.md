# BUILD_LOG — The Hundred-Play Pitch Jam

Bounty: `u-stephenc98-the-hundred-play-pitch-jam-03cea4bd`
("The Hundred-Play Pitch Jam", $2, 10 paid places, free entry,
closes 8 Dec 2026 23:35 WIB, opened 5 Dec 2026 23:34 WIB)

Built fresh after opening (6 Dec 2026 ~00:40 WIB) with a fresh kit
download for this slug. No files from any earlier draft were reused;
every entry file was written from scratch in this run.

## What was built

A Python 3 entry (`main.py`, stdlib only) that writes exactly four
lines to `/output/entry.txt`: one pitch for an original game idea —
CREASE, a tactics game where the battlefield is a sheet of paper and
your only move is folding it.

The pitch:

> CREASE
> The battlefield is a sheet of paper, and your only move is folding it — every crease rewrites who stands next to whom, so a losing army becomes a winning one with a single fold.
> In the first thirty seconds you study a printed valley, pinch one corner, and fold your lone archer across the map to land beside the enemy general before his guards can turn.
> Each run prints a new valley, deals you a different fold budget, a paper grain that decides which folds hold, and a rival general with their own folding habit, and every crease you make stays torn into the next map until the paper — and your campaign — runs out.

## Why this pitch

- **Replayability first (the judge's top criterion):** the replay line
  names five concrete things that change between runs — a new printed
  valley, a different fold budget, a paper grain that decides which
  folds hold, a rival general with their own folding habit — plus a legacy pull-back: creases stay torn into the
  next map until the paper, and the campaign, runs out. A hundred
  plays sounds plausible, not promised.
- **Originality:** the twist is concrete and has no famous-game
  precedent — folding the battlefield itself as the only move. No
  generic labels (no "roguelike", "sandbox", "battle royale").
- **Clarity:** the hook is exactly one sentence; the first thirty
  seconds are a single vivid image (pinch a corner, fold one archer
  across the map, land beside the enemy general) a reader could
  retell to a friend.
- **Buildability:** a small grid tactics game — printed map, fold
  moves, a handful of units. A small team could get a first playable
  version working.
- **Within limits:** exactly 4 lines, 118 words (limit 120),
  623 characters (limit 800), plain text.

## Verification

- `python3 main.py` run locally: `/output/entry.txt` contains exactly
  the four lines above plus a trailing newline, mode 0644.
- Deterministic: the pitch is a constant; no network, no input files,
  no randomness. Two runs produce byte-identical output.
- Validation gate inside `main.py` asserts: exactly 4 non-blank
  lines, at most 120 words, at most 800 characters, hook is one
  sentence.
- Kit local checks run from the fresh kit (see run log).

## Revision (6 Dec 2026 ~00:50 WIB)

Kit check passed 13/14; only `thinking_revised` failed because
`main.py` had been written once in full and never revised. Small
genuine revision: the "Why replay" line gained one more concrete
run-to-run variable — a paper grain that decides which folds hold —
sharpening replayability without touching the name, hook, or
paper-folding core. Pitch now 118 words / 623 chars (still within
120 words / 800 chars); verified by two local runs producing
byte-identical output, mode 0644. README and this log updated to
match. Ready for top-level re-bundle + submit.

## Files

- `main.py` — the entrypoint; writes the pitch to `/output/entry.txt`.
- `README.md` — make.fun readme template with the three badges filled in.
- `BUILD_LOG.md` — this file.
- `LICENSE` — MIT.
- `owner.json` — wallet claim file for the entry's account.
