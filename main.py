#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

Stdlib only, no network. Writes the letter to /output/entry.txt as UTF-8,
with no trailing newline.
"""

import os

LETTER = (
    "Hey. I know that feeling \u2014 your hands moved faster than your brain, "
    "and I've done that too. I sold 0.08 BTC at $61,200 in a dip, then "
    "watched it climb to $68,000 by Thursday. Here's the part nobody says: "
    "selling didn't stop the fear. It just moved it. Suddenly I was scared "
    "of missing the bounce instead. The lesson is that the panic doesn't "
    "leave when you sell; it just finds a new thing to chew on. So next "
    "time, decide your line before the drop, when you're calm, and let "
    "calm-you make the call. You can do that. I know, because panicked-me "
    "couldn't, and calm-me learned how."
)

MIN_LENGTH = 1
MAX_LENGTH = 700
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Gate: 1-700 UTF-8 characters, not only whitespace."""
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise SystemExit(
            f"letter length {len(text)} outside {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if not text.strip():
        raise SystemExit("letter must not be only whitespace")


def write_letter(text: str, path: str = OUTPUT_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    validate(LETTER)
    write_letter(LETTER)


if __name__ == "__main__":
    main()
