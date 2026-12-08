#!/usr/bin/env python3
"""Write the houseplant's one-line performance review of its caretaker.

The entry is a single line, in the plant's own voice: a scored review
with one concrete piece of evidence (the photographed yellow leaf)
and a verdict that lands at the end.
"""

import os

ENTRY = (
    "Watering: inconsistent. Light: borrowed. "
    "You photographed my yellow leaf for a \"diagnosis,\" "
    "then forgot the patient entirely. "
    "Two stars \u2014 one of them is pity."
)


def main() -> None:
    # Gate: exactly one line, 1-199 characters, not only whitespace.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
