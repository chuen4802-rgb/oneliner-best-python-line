#!/usr/bin/env python3
"""Write the competition entry line to /output/entry.txt.

The entry is a single line of Python. This program is fully
deterministic: no input, no network, no randomness, no clock. Every
run writes exactly the same bytes.
"""

import os

ENTRY = "print([round(((1+5**0.5)/2)**n/5**0.5) for n in range(10)])"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 500, "entry must be 1-500 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match ENTRY"
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
