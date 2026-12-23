#!/usr/bin/env python3
"""One-line elevator excuse: writes the entry text to /output/entry.txt."""
import os

LINE = (
    "I stopped between 9 and 10 because my inspection sticker expired in "
    "March and the landlord, who ignores every notice, is finally trapped "
    "with one."
)


def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
