#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast line to /output/entry.txt.
Deterministic: the same line on every run.
"""
import os

ENTRY = "My Wi-Fi shows full bars, then drops the second I join a call \u2014 it's not a network, it's a coward with a router and one good corner."

# The gate requires 1-180 characters of non-whitespace text.
assert 1 <= len(ENTRY) <= 180 and ENTRY.strip(), "entry out of gate bounds"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
