#!/usr/bin/env python3
"""Elevator excuse v3: total angle change after v2 sit-in ranked 1553/2077.

Cliche map banned here: broken/break, door-close and all-buttons kids,
inspection sticker, landlord, sit-in protest, mirror hair, staring
contest, floor tour. Axis shifted to a specific passenger this one
machine resents: Floor 6's parrot, which mimics the elevator's own
ding. Concrete image first, petty grudge, punchline held to the end:
a passenger thanked the parrot instead of the elevator.
"""
import os

LINE = (
    "I stopped between 9 and 10 because Floor 6's parrot rides me daily, "
    "mimics my ding perfectly, and this morning a passenger thanked it "
    "instead of me."
)


def main():
    assert len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
