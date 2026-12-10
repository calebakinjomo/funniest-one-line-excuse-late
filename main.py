#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt."""

import os

# One slow road, one slow pet, one twist: the tortoise holding you up was yours.
EXCUSE = "I had to wait for a tortoise to cross the road. It took twenty minutes. It was my tortoise."


def main() -> None:
    # The gate requires one line of 1-120 characters, not only whitespace.
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 120
    assert EXCUSE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
