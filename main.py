#!/usr/bin/env python3
"""Write the pillow's one-line complaint to entry.txt."""

import os
from pathlib import Path

LINE = (
    "You punch a dent into me, drool in it all night, then flip me over "
    "and call the dry side a fresh start."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 40 <= len(LINE) <= 200, "entry length out of reasonable range"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
