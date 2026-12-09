#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry.

One sentence: the funniest excuse for missing a deadline.
Run: python3 main.py
Writes the entry to /output/entry.txt (the only output path the
grader reads). Nothing is written next to this script.
"""

import os

ENTRY = (
    "I finished the report at 2am, my cat stepped on the "
    "keyboard and emailed the draft to my landlord, who replied "
    "asking about the rent."
)


def main() -> None:
    entry = ENTRY.strip()
    assert entry, "entry must be non-empty"
    assert 1 <= len(entry) <= 140, (
        f"entry must be 1-140 characters, got {len(entry)}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
