#!/usr/bin/env python3
"""Edited Down to Nothing.

The excuse: a reply that was typed on time, then softened again and
again so it would not sound eager, until two days later there was
nothing left of it to send. One line, written to entry.txt.
"""

import os

LATE_REPLY_EXCUSE = (
    "Sorry, I typed the reply, went to make it sound less eager, "
    "and edited it down to nothing over two days."
)


def choose_output_directory() -> str:
    """The grader names its directory; /output is the plain fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_excuse() -> None:
    # Contest guard: one line, 1-160 characters, never only whitespace.
    assert 1 <= len(LATE_REPLY_EXCUSE) <= 160, len(LATE_REPLY_EXCUSE)
    assert LATE_REPLY_EXCUSE.strip() == LATE_REPLY_EXCUSE
    directory = choose_output_directory()
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LATE_REPLY_EXCUSE)


if __name__ == "__main__":
    write_excuse()
