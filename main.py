#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant right
before it breaks production: a confident rollout decision that is
instantly, recognisably wrong.

The entry is validated against the competition gate before it is
written: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os
import sys

ENTRY = "I set the feature flag to 100% because 50% felt indecisive."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(entry: str) -> None:
    """Enforce the competition gate; refuse to write an invalid entry."""
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    chars = len(entry)
    if not 1 <= chars <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {chars}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
