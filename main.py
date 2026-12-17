#!/usr/bin/env python3
"""Write a house cat's one-line formal resignation letter.

The entry is a single line of at most 25 words. It is written to
``entry.txt`` inside the directory named by the ``MAKEFUN_OUTPUT_DIR``
environment variable (default ``/output``). If that location cannot be
written, the file falls back to sitting beside this script.
"""

import os
from pathlib import Path

ENTRY = (
    "Please accept my resignation: the neighbor now offers salmon "
    "without requiring 6 a.m. yowling, litter-box diplomacy, or "
    "affection you pretend not to notice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
