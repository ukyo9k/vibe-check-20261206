#!/usr/bin/env python3
"""Vibe Check entry for make.fun bounty u-pucuys-vibe-check-d15fe71b.

Writes one funny, specific line naming the vibe this codebase gives off
to /output/entry.txt. Pure standard library, no network, deterministic:
the same line is written on every run.
"""

import os

ENTRY_LINE = (
    "This codebase gives off the vibe of a repo whose only trusted file "
    "is helpers_final_v2.py, and nobody alive remembers what it actually "
    "helps with."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
