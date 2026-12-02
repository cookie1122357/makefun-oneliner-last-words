#!/usr/bin/env python3
"""Last words of a phone at 1% battery.

The entry is one line, spoken in the phone's own voice as the power
runs out. It is checked against the 200-character gate, then written
to /output/entry.txt for the sealed scorer.
"""

import os

LINE = "Battery's at 1%, so I'm switching to low-power mode: I'll only judge you silently."
LIMIT = 200


def validate(text):
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def run():
    text = validate(LINE)
    print(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return text


if __name__ == "__main__":
    run()
