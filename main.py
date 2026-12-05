#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal roast line to /output/entry.txt.
Deterministic, stdlib-only, no network, no external files.
"""

import os

ENTRY = (
    "My Wi-Fi shows full bars and delivers nothing, "
    "with the confidence of a bouncer who lets everyone in "
    "except the internet."
)


def main():
    # Gate self-check: entry must be 1-180 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
