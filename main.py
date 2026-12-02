#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a houseplant sends its owner after a week
without water to /output/entry.txt. Deterministic: no randomness,
no time, no environment input -- the same bytes every run.
"""

import os


def main() -> None:
    # One line, 11 words, 72 characters: inside the gate
    # (1-140 chars, at most 20 words, single line).
    line = "Seven days without water, and you've refilled your coffee machine twice."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
