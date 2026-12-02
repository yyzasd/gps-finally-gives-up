#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a navigation device says out loud at the moment it
gives up on you, to /output/entry.txt, as the bounty requires:
a single line of 1-200 characters, spoken by the GPS itself.

Candidates shortlisted against the judge's brief (GPS speaking, real laugh,
flat passive-aggressive device voice, instantly got, fresh wording — no
stock "recalculating" / "signal lost"):

1. "Your destination is on your left. It has been on your left for nine
   minutes. I am done helping you."
   — strong give-up, blames the driver; but the laugh is mostly the number.
2. "Make a U-turn when possible. I have said this fourteen times. I will
   not say it a fifteenth."
   — very GPS-voiced; the refusal is bureaucratic rather than a gut laugh.
3. "Turn left in 100 feet. Or don't. Honestly, at this point, I'm just
   describing the road and hoping."
   — funny confession, but the give-up is only implied, never acted on.
4. "I have taken you to the same gas station three times. I am not lost.
   You are. Goodbye."
   — good blame, but "Goodbye" does the quitting instead of the device.
5. "In 500 feet, turn right. You won't. I have the data. I am turning
   myself off now."
   — CHOSEN (revised from "I know you won't": the repetition added no
   surprise, while "I have the data" turns the prediction into deadpan
   evidence — the device citing its own logs). Canonical GPS opening,
   then the device predicts your disobedience from experience and proves
   it — the small betrayal and the blame land together — and it quits
   on the spot by switching itself off. The give-up is an act, not a
   description.
"""

import os

ENTRY = (
    "In 500 feet, turn right. You won't. I have the data. "
    "I am turning myself off now."
)


def main() -> None:
    # Guard the bounty gate: one line, 1-200 chars, no newline.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
