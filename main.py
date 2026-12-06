#!/usr/bin/env python3
"""Write the one-line vibe check for the make.fun bounty to /output/entry.txt.

The entry text is a single sentence; the program writes it plus a trailing
newline, deterministically, so repeated runs produce byte-identical output.
"""

import os

ENTRY_TEXT = (
    "This codebase gives off the vibe of a repo whose only trusted file is "
    "helpers_final_v2.py, and nobody alive remembers what it actually helps with."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Create the output directory if missing (never remove /output itself).
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # newline="\n" keeps the trailing line ending identical on any platform.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
