#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun bounty entry.

Writes a single one-line complaint from a pet cat about its human
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

ENTRY = "You bought me a bed, then act surprised when I sleep in the box it came in."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
