#!/usr/bin/env python3
"""One-star review, written by the cat.

Writes a single short one-star review, in the voice of a house cat, of
its owner's work-from-home setup, to /output/entry.txt.

The review is a fixed, hand-written text: the program is deterministic
and writes exactly the same bytes on every run.
"""

import os

ENTRY = (
    "One star. He took my sunny spot for a standing desk, types "
    "on my keyboard all day, then wonders why his emails say "
    "'hhhhhhhh.'"
)

# The gate requires 1 to 130 characters of non-whitespace UTF-8 text.
assert 1 <= len(ENTRY) <= 130 and ENTRY.strip(), "entry fails the gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
