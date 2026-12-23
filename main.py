#!/usr/bin/env python3
"""One-line elevator excuse: writes the entry text to /output/entry.txt."""
import os

LINE = (
    "I'm not stuck, I'm protesting: my inspection sticker expired in March, "
    "the landlord ignores every notice, so between 9 and 10 I trapped him "
    "inside one."
)


def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
