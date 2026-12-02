#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry (pure stdlib, Python 3.13).

Writes the single most dramatic, funniest line a houseplant nobody has
watered could say, in the plant's own voice, to /output/entry.txt.
The sealed scorer requires UTF-8 text of 1 to 140 characters, not only
white space.
"""

import os

LINE = 'You promised me water "tomorrow" \u2014 eleven tomorrows ago. I am now a raisin with opinions.'

# The sealed gate: 1 to 140 characters of UTF-8 text, not only white space.
MAX_CHARS = 140


def validate(line: str) -> None:
    """Fail loudly unless the line passes the gate exactly as the scorer reads it."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"line is {len(line)} characters, must be 1-{MAX_CHARS}")
    if not line.strip():
        raise SystemExit("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    line.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the grader reads this file, so the
    # program must fail loudly here instead of shipping a wrong entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
