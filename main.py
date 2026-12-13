#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late — I got emotionally invested in a pigeon's custody battle outside and had to see who got the breadcrumbs."


def main() -> None:
    if not ENTRY.strip() or "\n" in ENTRY or not 1 <= len(ENTRY) <= 200:
        raise ValueError("Entry must be a single non-empty line of 1-200 characters.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
