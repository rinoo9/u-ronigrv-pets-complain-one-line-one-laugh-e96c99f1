#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun bounty entry.

Writes a single one-line complaint from a pet cat about its human
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

ENTRY = "You bought me a bed, then act surprised when I sleep in the box it came in."

MAX_ENTRY_LEN = 200


def build_entry() -> str:
    """Return the entry line, guarded to stay a single short line."""
    line = ENTRY.strip()
    if "\n" in line or len(line) > MAX_ENTRY_LEN:
        raise ValueError("entry must be one line of at most 200 characters")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
