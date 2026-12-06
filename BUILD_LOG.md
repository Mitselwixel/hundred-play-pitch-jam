# BUILD_LOG — LAWKEEPER (The Hundred-Play Pitch Jam)

## 2026-12-06 — fresh rewrite

- Rewrote the entry from scratch around a new concept, LAWKEEPER: a town
  keeper who must keep a small town running while the council repeals one
  law of physics every dawn.
- Pitch drafted as exactly four lines (Name / Hook / Core loop / Why replay)
  in plain text, inside the 120-word / 800-character limits.
- `main.py` written stdlib-only, no network: it asserts the format limits
  (1–800 UTF-8 characters, at most 120 words, exactly 4 lines) and writes
  only to `/output/entry.txt`.
- Verified locally: ran `python3 main.py`, read back `/output/entry.txt`,
  confirmed 4 lines, counts within limits, clean plain text.
- `owner.json`, `LICENSE` (MIT), and `.gitignore` written fresh alongside.
