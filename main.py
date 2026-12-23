#!/usr/bin/env python3
"""Elevator excuse v2 upgrade: sit-in protest angle, twist held to the end.

Audit vs v1 ("I'm not stuck, I'm protesting: my inspection sticker
expired in March, the landlord ignores every notice, so between 9 and
10 I trapped him inside one."): v1 explains the landlord mid-line, so
the punchline leaks early. v2 opens with a denial + a concrete protest
image ("staged a sit-in") in the first 2 seconds, keeps the expired
sticker as the specific petty grudge, and saves "in a notice he
couldn't ignore" as the final twist. Same unsaturated angle (field is
door-close / all-buttons), sharper hook, 159/160 chars.
"""
import os

LINE = (
    "I didn't stop between 9 and 10. I staged a sit-in: my inspection "
    "sticker expired in March, and the landlord was finally trapped "
    "in a notice he couldn't ignore."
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
