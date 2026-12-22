#!/usr/bin/env python3
"""Upgrade one plain egg with a single smart addition: Parmesan.

The cheese goes into the pan first, so it fries into a crisp, lacy
skirt under the egg while a lid steam-sets the white. No flipping,
no extra pan, and the yolk stays molten.
"""

import os
from pathlib import Path

MAX_CHARS = 180
OUTPUT_NAME = "entry.txt"

# Built from clauses so the technique reads in cooking order:
# cheese first, egg on top, lid on, then the payoff.
CLAUSES = (
    "Scatter a thin Parmesan layer in a hot nonstick pan",
    "crack the egg over it",
    "cover 60 seconds to steam-set the white",
    "then lift: crisp cheese skirt, molten yolk, no flipping",
)

LINE = ", ".join(CLAUSES) + "."


def check(line: str) -> str:
    """Enforce the bounty format: one plain-text line under the cap."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 0 < len(line) < MAX_CHARS:
        raise ValueError(f"entry must be under {MAX_CHARS} characters")
    if "#" in line or "://" in line or "www." in line:
        raise ValueError("entry must not contain hashtags or URLs")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
