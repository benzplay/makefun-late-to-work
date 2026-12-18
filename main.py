#!/usr/bin/env python3
"""Write a one-line excuse for being late to work."""

from pathlib import Path

ENTRY = (
    "Sorry I'm late: I tried SnoozeLoop, the alarm app that snoozes itself, "
    "hides your keys, and delivers you to work fashionably late, download it free."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Check the bounty gate: one line, one sentence, at most 160 characters."""
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
