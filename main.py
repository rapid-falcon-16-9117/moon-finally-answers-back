#!/usr/bin/env python3
"""The Moon Finally Answers Back.

Writes the Moon's one-line comeback to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt as a fallback).
"""

import os
import sys

ENTRY = "Tommy wished on me for a dog every night for 312 nights. On the 313th, he stopped wishing. Tonight I barked back \u2014 313 nights late."


def main() -> int:
    # Gate: the competition requires 1-240 characters of UTF-8 text.
    count = len(ENTRY)
    if not 1 <= count <= 240:
        print(f"ERROR: entry is {count} characters, outside the 1-240 cap",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
