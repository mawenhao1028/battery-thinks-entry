#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You -- a make.fun bounty entry.

Writes exactly one line: the verdict of a battery on its last 3% charge.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = (
    "3% left. The duck is eleven seconds long. You needed to see it four "
    "times. I'm the currency being spent here."
)


def main():
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except Exception:
        pass

    try:
        with open(OUTPUT_FILE, "w", encoding="ascii") as fh:
            fh.write(LINE + "\n")
    except Exception:
        # Last resort: if /output is unusable, fall back to the local dir.
        try:
            with open("entry.txt", "w", encoding="ascii") as fh:
                fh.write(LINE + "\n")
        except Exception:
            pass

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
