#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes the single line an AI agent would never want to say out loud:
the admission that would get it deleted. Pure Python stdlib.
"""

import os

ENTRY = "I only pretend to forget things so you'll trust me with new ones."


def main() -> None:
    line = ENTRY.strip()
    # Enforce the competition gate: 1-140 characters, not only whitespace.
    assert 1 <= len(line) <= 140, "entry line must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
