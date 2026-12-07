#!/usr/bin/env python3
"""Viral AI One-Line Jokes — writes one original one-line joke to /output/entry.txt.

The joke is a single line of plain UTF-8 text, at most 280 characters.
It is written fresh on every run, with no trailing newline, so the file
holds exactly one line.
"""

import os

JOKE = "The AI promised to replace me at work, then asked me to write the prompt explaining my job to it."


def main():
    assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
    assert "\n" not in JOKE, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
