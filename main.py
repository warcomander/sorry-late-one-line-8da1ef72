#!/usr/bin/env python3
"""Missing the Other Ha.

A laugh trimmed by half to look less keen, then mourned for two days:
the smallest possible edit with the longest possible hangover. This
program delivers that confession as a single line in entry.txt.
"""

import os
from pathlib import Path

CONFESSION = "Sorry, I typed 'haha', cut it to 'ha' so I wouldn't seem keen, then spent two days missing the other ha."


def main() -> None:
    if not 1 <= len(CONFESSION) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(CONFESSION)}")
    if "\n" in CONFESSION or CONFESSION != CONFESSION.strip():
        raise ValueError("entry must be one trimmed line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CONFESSION, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
