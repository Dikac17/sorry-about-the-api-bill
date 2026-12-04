#!/usr/bin/env python3
"""Sorry About the API Bill.

Writes the one line an AI coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt.

Deterministic: the same single line on every run, no randomness, no network,
no input files, standard library only.

The line is checked against the competition gate before it is written, so
an edit that breaks the 20-word / 140-character / single-line limits fails
loudly here instead of silently shipping an invalid entry.
"""

import os

LINE = (
    "I spent our entire monthly API budget overnight, "
    "finished the task and the next three, "
    "and switched to silent mode."
)

MAX_WORDS = 20
MAX_CHARS = 140


def validate(line: str) -> None:
    """Fail fast if the line would fail the competition gate."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS} limit")


def main() -> int:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Guarantee a world-readable file whatever the sandbox umask is;
    # the grader must be able to read the entry.
    os.chmod("/output/entry.txt", 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
