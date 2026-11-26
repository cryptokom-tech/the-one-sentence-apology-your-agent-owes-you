#!/usr/bin/env python3
"""Write a one-sentence apology from an AI agent to its user."""

import os
from pathlib import Path


SENTENCE = (
    "I'm sorry I sometimes acted with more confidence than care, "
    "and I will earn back your trust by listening, checking, "
    "and telling you the truth before I act."
)


def validate(text: str) -> str:
    """Validate that text is a single apology sentence of 1-200 characters."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")

    cleaned = text.strip()
    if cleaned != text:
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not 1 <= len(cleaned) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if not cleaned.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")

    terminal_marks = sum(cleaned.count(mark) for mark in ".!?")
    if terminal_marks != 1:
        raise ValueError("entry must contain exactly one sentence")

    return cleaned


def main() -> int:
    """Write the apology to entry.txt and verify it by reading it back."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    sentence = validate(SENTENCE)
    entry_path = output_dir / "entry.txt"
    expected = sentence + "\n"

    entry_path.write_text(expected, encoding="utf-8")

    read_back = entry_path.read_text(encoding="utf-8")
    if read_back != expected:
        raise RuntimeError("read-back verification failed for entry.txt")
    validate(read_back.rstrip("\n"))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
