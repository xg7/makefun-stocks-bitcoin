#!/usr/bin/env python3
"""One-line verdict: AI stocks or Bitcoin, one year out.

Writes a single 135-character line to /output/entry.txt.
The line takes a side (Bitcoin) and gives the reason in one sentence.
"""

import os

CLAUSES = [
    "Bitcoin wins",
    "AI stocks are priced for a perfect future",
    "but Bitcoin is priced for an imperfect world",
    "and the world never disappoints",
]

EXPECTED_CHARS = 135
GATE_MAX = 180


def join_clauses(clauses):
    first, *rest = clauses
    text = first + ": " + rest[0]
    for clause in rest[1:]:
        text += ", " + clause
    return text + "."


def main():
    entry = join_clauses(CLAUSES)
    if len(entry) != EXPECTED_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, expected {EXPECTED_CHARS}")
    if len(entry) > GATE_MAX:
        raise ValueError("entry is over the character limit")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
