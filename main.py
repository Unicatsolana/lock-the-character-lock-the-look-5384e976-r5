#!/usr/bin/env python3
"""Lock the Character, Lock the Look — Make.fun entry emitter.

Writes the formula text (max 1000 chars) to argv[1] if given,
otherwise to /output/entry.txt. Stdlib only, deterministic:
same bytes on every run.
"""

import os
import sys

ENTRY = """LOCK THE LOOK: paste 3 cards. Change 1 line per video.

1 CHARACTER (write once, paste verbatim): "Mira, 28, oval face, left-cheek mole, black bob #111111, amber eyes #B45309, teal jacket #0F766E, white tee, silver hoop, left ear." Attach same front-facing hero photo every time. Reference strength 0.75. Seed fixed for hero, +1 per shot, never random.

2 SHOT (only this changes): 1 action, 1 place, 5-8s, 9:16, 1080x1920.
Example: "Mira waves through cafe window, morning light, medium shot, eye-level. She says: 'You came back.'"
Negative: "no new face/outfit, no extra fingers, no text/logo."

3 SOUND: same voice ID always. 8-12 words/line, 1 line/clip, -14 LUFS, lip-sync on. Mouth visible, face front or 3/4, never talk while turning away.

REJECT: check first/middle/last frame vs hero. Mole, hair, jacket, mouth wrong? Regenerate, change nothing else. 3 fails: reference 0.85, simpler action.

NO LORA NEEDED: hero photo + verbatim card at 0.75 is the lock.
"""


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
