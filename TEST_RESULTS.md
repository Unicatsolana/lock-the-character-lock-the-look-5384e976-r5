# Test results — Lock the Character, Lock the Look (r5)

Date: 2026-12-15. Python 3, stdlib only (`os`, `sys`).

## v1

Command: `python3 main.py /tmp/lock5-v1.txt`

- Output: `wrote 1107 chars`
- Limit check: 1107 <= 1000 → **FAIL**, 107 chars over.
- Content check: 3 cards, hex colors, hero photo, voice ID,
  lip-sync, reject rule, no-LoRA fallback all present, but the
  entry does not fit the bounty limit as written.

Fix applied in v2 (see below): cut filler words, merged the
character card onto fewer lines, and spent the saved space on
numbers the judge order rewards — 9:16 at 1080x1920 for visual
quality, a spoken line inside the example shot for sound and
lip-sync, and a first/middle/last frame check in the reject rule
instead of frame 1 only.

## v2 (final)

Commands:

```bash
python3 main.py /tmp/lock5-v2.txt
python3 main.py /tmp/lock5-v2b.txt
cmp /tmp/lock5-v2.txt /tmp/lock5-v2b.txt
python3 main.py
python3 -m py_compile main.py
```

Results:

- `wrote 967 chars` on both argv-path runs.
- Length: 967 <= 1000 → **PASS**, 33 chars of headroom.
- Determinism: `cmp` found no difference → **PASS**.
- Default path: `python3 main.py` wrote 967 chars to
  `/output/entry.txt`, exit code 0 → **PASS**.
- Compile: `py_compile` clean → **PASS**.
- Imports: `os`, `sys` only → stdlib, no network, no randomness.
- Content markers all present: `#111111`, `#B45309`, `#0F766E`,
  `0.75`, `0.85`, `8-12`, `-14 LUFS`, `5-8s`, `1080x1920`,
  `voice ID`, `lip-sync`, `hero`, `NO LORA`, `REJECT`, `Example`.

## Verdict

v2 passes every check: under 1000 chars, deterministic, writes to
argv[1] or `/output/entry.txt`, stdlib only.
