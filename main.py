#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — entry writer (pure stdlib).

Writes the winning one-line pitch to /output/entry.txt, deterministically.
"""

import os

LINE = "Why waddle to work when you can toboggan? One cube under your belly, downhill both ways."

# Gate: /output/entry.txt must hold 1-199 characters (RULES.txt).
MAX_CHARS = 199


def write_entry(path, line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(line)))
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt", LINE)


if __name__ == "__main__":
    main()
