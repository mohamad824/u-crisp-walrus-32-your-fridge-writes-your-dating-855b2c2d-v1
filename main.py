#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile - entry generator.

Writes a single dating-profile line, in the fridge's voice, to
/output/entry.txt. The line is based on the specific, slightly
embarrassing contents the fridge has been quietly judging.
"""

import os

LINE = (
    "Written by my fridge: emotionally cold, physically colder — "
    "home to 47 sauce packets, one lonely egg, and cheese older "
    "than my last relationship. I keep leftovers, not grudges."
)

# Competition limit: a single line of 1-200 UTF-8 characters.
MIN_CHARS = 1
MAX_CHARS = 200

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            f"Line must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(LINE)}"
        )
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("Line must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
