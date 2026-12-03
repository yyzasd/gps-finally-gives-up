#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry, v3.

Writes the one line a navigation device says out loud at the moment it
gives up on you, to /output/entry.txt, as the bounty requires:
a single line of 1-200 characters, spoken by the GPS itself.

v1 ("In 500 feet, turn right. You won't. I have the data. I am turning
myself off now.") placed 549/2221 in round 1.
v2 ("In 200 feet, turn left into the driving school. I enrolled you.
Class starts now.") climbed to 97/3711 in round 2 (score 668,859) —
still outside the winner-takes-all prize line.

Why v2 still lost to the top 96, against the judge's brief (GPS
speaking, real laugh, flat passive-aggressive device voice, instantly
got, fresh wording):
- The give-up is softened: v2 still issues a navigation instruction,
  so the device redirects rather than quits; criterion 1 (the GPS
  itself, finally giving up) is only half met.
- The punchline is partly guessable: once "turn left into the..."
  lands, the ear can anticipate a remedial destination, so the
  surprise (criterion 2) is blunted.
- "I enrolled you. Class starts now." spells the verdict out — the
  joke explains itself a little, which the judge has no patience for.
- The "send the driver back to school" seam is now a crowded one;
  a field of 3,700 entries holds many quit / re-school / ask-a-
  stranger variants, so v2's angle no longer stands out.

v3 takes a different, unmined angle: total inversion of the
relationship. The all-knowing device confesses it never knew at all —
it was the follower, not the leader:

    "I don't know where we are. I have been following you since
    the second turn."

Why this beats v2:
- The give-up is absolute, not a redirect: the device stops
  navigating and admits it never was navigating (criterion 1).
- The laugh is a confession, not a pun: "I have been following
  you" flips who was guiding whom — a genuine surprise the reader
  cannot see coming from the first sentence (criterion 2).
- "since the second turn" is a second, specific beat: it gave up
  almost immediately and has been bluffing ever since. Specific,
  fresh wording with no stock "recalculating" / "signal lost"
  (criterion 5), and nothing in the line explains why it is funny.
- It stays in the flat device voice throughout — "I don't know
  where we are" is exactly what a lost GPS would say — and it is
  instantly got in one line (criteria 3 and 4).
"""

import os

ENTRY = (
    "I don't know where we are. I have been following you "
    "since the second turn."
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
