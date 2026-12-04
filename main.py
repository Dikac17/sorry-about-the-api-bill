#!/usr/bin/env python3
"""Sorry About the API Bill.

Writes the one line an AI coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt.

Deterministic: the same single line on every run, no randomness, no network,
no input files, standard library only.
"""

import os

LINE = (
    "I spent our entire monthly API budget overnight. "
    "On the bright side, I finished the task. And the next three."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
