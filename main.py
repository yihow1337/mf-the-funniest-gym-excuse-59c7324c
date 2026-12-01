#!/usr/bin/env python3
"""Write this entry's one-line gym excuse to the competition output directory.

The line lives in entry.txt next to this file; main.py copies it out verbatim
(minus the trailing newline) so every run writes identical bytes.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_line():
    """Return the single line of entry.txt, without its trailing newline."""
    with open(SOURCE, encoding="utf-8") as handle:
        lines = handle.read().splitlines()
    if len(lines) != 1:
        sys.exit(f"entry.txt must hold exactly one line, found {len(lines)}")
    return lines[0]


def main():
    line = load_line()

    # Gate: UTF-8 text, 1 to 200 characters, not only white space.
    if not 1 <= len(line) <= 200:
        sys.exit(f"entry must be 1 to 200 characters, got {len(line)}")
    if not line.strip():
        sys.exit("entry must not be only white space")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    print(f"{len(line)} chars -> {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
