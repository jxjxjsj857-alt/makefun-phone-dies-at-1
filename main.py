#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes exactly one funny line about a phone dying at 1% battery
(1-140 characters) to /output/entry.txt.
"""

import os

JOKE = (
    "At 1%, my phone and I both say 'just one more minute' — "
    "we're both lying, but only one of us dies proving it."
)


def main() -> None:
    if not 1 <= len(JOKE) <= 140:
        raise ValueError(f"joke must be 1-140 characters, got {len(JOKE)}")
    if "\n" in JOKE or not JOKE.strip():
        raise ValueError("joke must be one non-empty line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
