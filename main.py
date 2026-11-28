#!/usr/bin/env python3
"""The Moon Finally Answers Back.

Writes a single line — the Moon's comeback to everyone who has ever
stared up at it, wished on it, howled at it, or made it a late-night
promise — to /output/entry.txt.

The entry is validated against the competition gate (1-240 UTF-8
characters, not only whitespace) before anything is written, and the
bytes on disk are verified against the validated entry afterwards.

Deterministic: every run writes exactly the same bytes.
"""

from pathlib import Path

ENTRY = "I heard every wish. I granted none. You're welcome \u2014 most of them were terrible."

OUTPUT = Path("/output/entry.txt")

# Competition gate for the entry: a UTF-8 text of 1-240 characters
# that is not only whitespace.
MIN_LENGTH = 1
MAX_LENGTH = 240


def validate_entry(entry: str) -> str:
    """Check the entry against the competition gate, return it unchanged.

    Fails loudly instead of writing a file that the gate would reject:
    non-string input, text that is not valid UTF-8, a length outside
    1-240 characters, or an entry that is only whitespace.
    """
    if not isinstance(entry, str):
        raise TypeError("ENTRY must be a string")
    encoded = entry.encode("utf-8")  # raises UnicodeEncodeError if invalid
    if encoded.decode("utf-8") != entry:
        raise ValueError("ENTRY is not valid UTF-8 text")
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"ENTRY must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("ENTRY must not be only whitespace")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(entry, encoding="utf-8")
    # Verify the bytes on disk are exactly what was validated.
    if OUTPUT.read_bytes() != entry.encode("utf-8"):
        raise RuntimeError("verification failed: /output/entry.txt mismatch")


if __name__ == "__main__":
    main()
