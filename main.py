#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry, v2.

Writes the one line a navigation device says out loud at the moment it
gives up on you, to /output/entry.txt, as the bounty requires:
a single line of 1-200 characters, spoken by the GPS itself.

v1 ("In 500 feet, turn right. You won't. I have the data. I am turning
myself off now.") placed 549/2221 in round 1 — far from the prize line.
v2 takes a completely different angle: instead of the device predicting
disobedience and switching itself off, it gives up on the driver as a
navigable human and reassigns them to remedial training.

Fresh candidates weighed against the judge's brief (GPS speaking, real
laugh, flat passive-aggressive device voice, instantly got, fresh
wording — no stock "recalculating" / "signal lost"):

1. "I have been guessing since the second turn. Good luck. I am
   going home."
   — good confession, but "going home" is a generic quit; the joke
   ends on a shrug rather than a punch.
2. "You have driven past your destination six times. I am leaving
   you here. Walk the rest."
   — clear give-up and blame, but the punishment (walking) is
   predictable once the setup lands.
3. "Roll down your window and ask that man. He knows. I don't."
   — funny abdication, but the device surrendering to a stranger
   reads more helpless than fed up.
4. "This is my last turn. You are on your own from here. I have
   filed for a new driver."
   — nice firing-the-driver twist, but "filed for a new driver" is
   a beat too cute for the flat device voice.
5. "In 200 feet, turn left into the driving school. I enrolled you.
   Class starts now."
   — CHOSEN. Opens with the most canonical GPS phrasing there is,
   so the ear expects a normal instruction; the destination turns
   out to be a driving school, which is the device's verdict on
   the driver delivered as a routing command. "I enrolled you"
   is the betrayal — the device has gone behind the driver's back
   and signed them up — and "Class starts now" closes it with
   bureaucratic finality, no pleading, no explanation. The give-up
   is an act (it stops navigating and starts schooling), the blame
   is total, and every word sounds like something the flat voice
   in the dashboard would say.
"""

import os

ENTRY = (
    "In 200 feet, turn left into the driving school. I enrolled you. "
    "Class starts now."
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
