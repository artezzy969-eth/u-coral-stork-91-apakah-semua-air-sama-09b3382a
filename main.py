#!/usr/bin/env python3
"""One-line entry for the make.fun bounty "Apakah semua air sama?".

Writes a single line of Indonesian copy answering whether all water is
the same -- and why -- to entry.txt. Python 3.13, standard library only,
no network access, deterministic output.
"""

import os
from pathlib import Path

LINE = "Air yang kau minum pagi ini pernah diminum dinosaurus jutaan tahun lalu \u2014 sama airnya, beda zamannya."


def main() -> None:
    if not 1 <= len(LINE) <= 140 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be a single non-blank line of 1-140 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
