#!/usr/bin/env python3
"""Write one excuse for forgetting a birthday to entry.txt.

The joke is in the timing: the narrator did remember, in the small
hours, and took the one precaution guaranteed to be undone by basic
hygiene. A specific time and a scoreboard ending keep it short,
human, and self-incriminating rather than blaming a device.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I remembered your birthday at 2:47 a.m., wrote it on my hand, "
    "then washed my hands like a responsible adult. Soap: 1, friendship: 0."
)

MAX_CHARS = 200


def validated_line(text: str) -> str:
    """Return text only if it is exactly one non-empty line within the cap."""
    if not text or text != text.strip():
        raise ValueError("excuse must be non-empty with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} characters, over {MAX_CHARS}")
    return text


def main() -> int:
    line = validated_line(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
