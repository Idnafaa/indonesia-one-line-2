#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Indonesia in One Line".

Running this file produces the deliverable the bounty grades: a single
line of text at /output/entry.txt (UTF-8, between 1 and 280 characters)
that pitches Indonesia to a reader who has never visited.
"""

import os

TARGET = os.path.join(os.sep, "output", "entry.txt")

# The pitch, assembled from its three beats: morning, midday, evening.
MORNING = "Indonesia is 17,000 islands where sunrise hits Borobudur's stone bells, "
MIDDAY = "lunch is rendang that took all morning, "
EVENING = (
    "and sunset turns Raja Ampat's water into liquid glass "
    "— one country, a thousand trips in a single flight."
)


def build_line() -> str:
    """Join the three beats into the one submitted line."""
    return MORNING + MIDDAY + EVENING


def main() -> None:
    line = build_line()
    # The gate only accepts 1..280 characters, so fail loudly if that breaks.
    if not 1 <= len(line) <= 280:
        raise SystemExit(f"line has {len(line)} characters, outside 1..280")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
