#!/usr/bin/env python3
"""One Bold Line — a single-sentence prediction for crypto and AI in 2027.

Running this program writes the entry line, byte for byte, to
/output/entry.txt as UTF-8 with no trailing newline.
"""

import os
import sys

PREDICTION = (
    "Bitcoin closes 2027 above $250,000 — not on funds or nations, but on "
    "AI agents saving their earnings in BTC: buyers that never sleep "
    "and never sell."
)

DESTINATION = "/output/entry.txt"


def entry_text():
    """Return the one line this program exists to publish."""
    return PREDICTION


def guard(line):
    """Refuse to publish anything that is not a single short line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    size = len(line)
    if size < 1 or size > 200:
        raise ValueError("entry length %d outside 1..200" % size)
    if not line.endswith("."):
        raise ValueError("entry must end as a complete statement")
    return line


def publish(text):
    folder = os.path.dirname(DESTINATION)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    publish(guard(entry_text()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
