#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a birthday."""

import os
from pathlib import Path

LINE = (
    "I didn't forget your birthday — I spent it hiding from the group chat, "
    "because I'd already eaten the cake slice I promised to bring you."
)


def main() -> None:
    # The deliverable is exactly one line of at most 200 characters.
    assert "\n" not in LINE and len(LINE) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
