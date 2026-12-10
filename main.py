#!/usr/bin/env python3
"""Monday Morning Excuses Marathon — make.fun entry.

Writes one elaborate, funny, convincing excuse for being late on a
Monday morning to /output/entry.txt. Stdlib only, fully deterministic:
the same excuse every run, well inside the 1-280 character gate.
"""

import os

EXCUSE = (
    "Sorry I'm late — my front door's fingerprint lock picked this "
    "morning to forget who I am, so I spent twenty minutes negotiating "
    "with my own front door while my coffee went cold on the wrong "
    "side of it."
)


def main() -> None:
    text = EXCUSE.strip()
    if not text:
        raise ValueError("excuse is empty")
    if len(text) > 280:
        raise ValueError(f"excuse is {len(text)} chars, must be 1-280")
    if "\n" in text:
        raise ValueError("excuse must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
