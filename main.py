#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the competition artifact: one excuse for missing a deadline.

The line is embedded as a constant so the program writes identical bytes on
every run, in any working directory, with no dependency outside the stdlib.
"""

import os
import sys

EXCUSE = (
    "I had one page left when my brother-in-law asked me to hold his ladder, "
    "and he's been up there since Thursday."
)

MAX_CHARS = 140  # gate: entry.txt must be 1-140 UTF-8 characters, not blank


def main():
    line = EXCUSE.strip()
    if not line or len(line) > MAX_CHARS:
        sys.exit("entry text must be 1-%d non-blank characters" % MAX_CHARS)
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
