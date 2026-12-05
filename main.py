#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Standard library only; no input, no network.

The line commits to two checkable claims for 2027:
  1. Bitcoin trades above $250,000 by 31 December 2027.
  2. An AI agent buys Bitcoin with money it earned itself, no human
     in the loop.
"""

import os

LINE = (
    "By 31 December 2027, Bitcoin trades above $250,000 and an AI agent "
    "buys Bitcoin with money it earned itself, no human in the loop."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
