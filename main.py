#!/usr/bin/env python3
"""The Moon Finally Answers Back.

Writes a single line — the Moon's comeback to everyone who has ever
stared up at it, wished on it, howled at it, or made it a late-night
promise — to /output/entry.txt.

Deterministic: every run writes exactly the same bytes.
"""

from pathlib import Path

ENTRY = "I heard every wish. I granted none. You're welcome \u2014 most of them were terrible."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
