#!/usr/bin/env python3
"""Houseplant out-of-office entry writer.

Writes the single funniest out-of-office auto-reply a houseplant
would send to <output>/entry.txt. The line is fixed: every run
produces the exact same bytes, with no network, no randomness
and no environment variables required.

The joke is the plant's own life doing the talking: months of
photosynthesis with no water, and the punchline hands the urgent
mail to an even thirstier colleague, the cactus.
"""

import os
import sys

ENTRY = "Out of office: photosynthesizing since March, still no water. Urgent? Ask the cactus - he's drier than me."
MAX_CHARS = 120


def main() -> int:
    if len(ENTRY) > MAX_CHARS or not ENTRY.strip():
        print("entry fails the length gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
