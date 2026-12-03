#!/usr/bin/env python3
"""Funniest Doomsday Prediction — make.fun text-micro entry.

Prints the one-line doomsday prediction to stdout and writes the exact
same bytes to entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to an
output/ directory next to this script).
"""

import os
import sys

ENTRY = (
    "December 31, 2026 \u2014 the world ends at midnight because the "
    "universe forgot to renew its subscription and the free trial ran out."
)


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    text = ENTRY
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 characters, got %d" % len(text))
    sys.stdout.write(text + "\n")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
