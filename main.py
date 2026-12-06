"""Roast Your Wi-Fi — round 2 entry for make.fun.

One line, at most 200 characters. Pure standard library.
Writes the roast to /output/entry.txt and prints the character count.
"""

import os

ROAST = "My Wi-Fi has two speeds: instant for memes, and 'reconnecting' the second my job depends on it."

LIMIT = 200


def main():
    line = ROAST.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, over the {LIMIT} limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters to /output/entry.txt")
    with open("/output/entry.txt", encoding="utf-8") as handle:
        saved = handle.read().rstrip("\n")
    if saved != line:
        raise ValueError("written entry does not match the roast line")
    print("verified: entry on disk matches the roast line")


if __name__ == "__main__":
    main()
