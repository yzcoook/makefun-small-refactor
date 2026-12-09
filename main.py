#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line - make.fun entry.

Writes a single-line commit message to /output/entry.txt:
the funniest line an AI agent could post after its 'small refactor'
quietly touched 214 files.
"""

import os

LINE = "small refactor: touched 214 files, changed nothing important, would do it again"

# The gate requires one line of 1-199 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 199, "entry line must be a single line of 1-199 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
