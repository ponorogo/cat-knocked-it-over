#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

One unrepentant line from the cat: it wasn't destruction, it was
collecting on years of 3 a.m. doors screamed open while the human
pretended to sleep.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Consider that collected for every 3 a.m. door I screamed open "
    "while you pretended to sleep."
)


def main() -> int:
    # Validate: single line, well under the 280-character limit,
    # and under the 140-byte target.
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY
    assert len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) <= 140, len(ENTRY.encode("utf-8"))

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
