#!/usr/bin/env python3
"""Edited Down to Nothing — a one-line excuse for a late reply.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader sets
MAKEFUN_OUTPUT_DIR), falling back to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry, I typed the reply, went to make it sound less eager, "
    "and edited it down to nothing over two days."
)


def main() -> None:
    # Gate guard: the excuse must stay within the 1-160 character limit
    # and must never be only whitespace.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
