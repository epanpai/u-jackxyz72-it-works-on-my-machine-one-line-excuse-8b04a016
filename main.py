#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — entry program.

Writes one line to /output/entry.txt. The excuse is a specific
confession, not a generic bug joke: a hard-coded admin ID, a cache
stuck in March, a 3 a.m. test, and the CEO clicking Pay twice at
9:03 — the exact thing that differed, the exact hours, and the
exact person watching.
"""

import os

LINE = (
    "It works on my machine: I hard-coded my ID as the only admin, "
    "my cache still thinks it's March, and I tested at 3 a.m. "
    "\u2014 the CEO found all three clicking Pay twice at 9:03."
)


def check(line: str) -> str:
    """Enforce the gate locally: one line, 1-200 characters, not blank."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, gate is 1-200")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path}: {len(line)} chars, {len(line.split())} words")


if __name__ == "__main__":
    main()
