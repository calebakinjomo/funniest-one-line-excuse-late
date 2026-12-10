#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt."""

import os

EXCUSE = "I got stuck behind a tractor, a hearse, and a man walking his tortoise \u2014 in that order."


def main() -> None:
    # The gate requires one line of 1-120 characters, not only whitespace.
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 120
    assert EXCUSE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
