"""Typing Dots, Then Nothing: write one line (<=140 chars) to /output/entry.txt.

Candidates were drafted and sparred against the published judge criteria:
surprising turn on the typing dots first, then exactly one believable
personal detail, then a clean punch on first read. The kettle line won:
the silence becomes evidence about the writer's own evening, and the
only reply comes from the one thing in the kitchen that answers.
"""

import os

CANDIDATES = [
    "Typing dots, then nothing: I put the spare key back in the drawer, with my other almosts.",
    "The dots vanished, so I hung my good shirt back up — rejected again, this time by three dots and a silence.",
    "Dots gone. I deleted my ready-made 'haha, exactly' and went back to watering the plant that's been dead since March.",
    "She typed for ages, then nothing. I told the kettle. It whistled. Finally, a reply.",
    # Winner after tightening: "confided" raises the stakes, the chipped
    # kettle is the single lived-in detail, and the last beat lands clean.
    "The dots vanished, so I confided in my chipped kettle. It whistled. Finally, a reply.",
]

LINE = CANDIDATES[-1]


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
