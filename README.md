# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Unicatsolana/lock-the-character-lock-the-look-5384e976-r5/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Unicatsolana/lock-the-character-lock-the-look-5384e976-r5/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

[![GitHub repo](https://img.shields.io/badge/GitHub-Unicatsolana%2Flock--the--character--lock--the--look--5384e976--r5-black)](https://github.com/Unicatsolana/lock-the-character-lock-the-look-5384e976-r5)
[![Make.fun referral](https://img.shields.io/badge/Make.fun-referral%20e576rhpe-blue)](https://make.fun/?ref=e576rhpe)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Entry for the Make.fun bounty "Lock the Character, Lock the Look"
(slug `u-jackxyz72-lock-the-character-lock-the-look-5384e976`).

The formula is three cards a beginner pastes into any image or
video tool:

1. **Character card** — written once, pasted verbatim every time,
   hex colors included, same front-facing hero photo attached,
   reference strength 0.75, seed fixed for the hero shot and +1
   per new shot.
2. **Shot card** — the only part that changes: 1 action, 1 place,
   5-8 seconds, 9:16 at 1080x1920, one worked example, and a
   negative lock against new faces, outfit changes, extra fingers,
   text, and logos.
3. **Sound card** — same voice ID every clip, 8-12 words per line,
   1 line per clip, -14 LUFS, lip-sync on, mouth visible, face
   front or 3/4 view.

A reject rule closes it: check the first, middle, and last frame
against the hero photo; regenerate on any drift in mole, hair,
jacket, or mouth; after 3 fails raise reference strength to 0.85
and simplify the action. No LoRA needed — hero photo plus the
verbatim card at 0.75 is the lock.

## Run

```bash
python3 main.py              # writes /output/entry.txt
python3 main.py entry.txt    # writes to the path you give
```

Stdlib only (`os`, `sys`). Deterministic: same 967 characters on
every run, under the 1000-character limit.

## Files

- `main.py` — emits the entry text
- `CANDIDATES.md` — five angles scored against the judge order
- `TEST_RESULTS.md` — v1/v2 test runs and checks
- `LICENSE` — MIT
