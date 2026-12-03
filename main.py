#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for bounties
on make.fun to /output/entry.txt for judging. The gate requires UTF-8 text
of 1 to 200 characters, so the line is checked before it is written.
"""

import os

ENTRY = (
    "It sniffed the rubric for a thousand tokens, then shipped a README "
    "so confident it calls losing 'a bold experiment'."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
