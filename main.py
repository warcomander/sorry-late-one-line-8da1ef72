#!/usr/bin/env python3
"""Missing the Other Ha.

A laugh trimmed by half to look less keen, then mourned for two days:
the smallest possible edit with the longest possible hangover. This
program delivers that confession as a single line in entry.txt.

Output contract: ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``)
contains exactly the confession — UTF-8, no trailing newline, one line,
104 of the 160 allowed characters.
"""

import os
from pathlib import Path

CONFESSION = "Sorry, I typed 'haha', cut it to 'ha' so I wouldn't seem keen, then spent two days missing the other ha."


MAX_CHARS = 160


def validate(text: str) -> None:
    """Guard the contest contract: one clean line, well inside the cap."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must be one trimmed line")
    if any(ch in text for ch in "\r\n\t"):
        raise ValueError("entry must not contain line breaks or tabs")
    if "  " in text:
        raise ValueError("entry must use single spaces")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")


def write_entry(out_dir: Path) -> Path:
    """Write the confession and verify the file reads back byte-exact."""
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(CONFESSION, encoding="utf-8", newline="\n")
    if entry_path.read_bytes() != CONFESSION.encode("utf-8"):
        raise OSError(f"readback mismatch writing {entry_path}")
    return entry_path


def main() -> None:
    validate(CONFESSION)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
