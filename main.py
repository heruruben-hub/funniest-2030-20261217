#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one wholesome, plausible one-line prediction about 2030
to /output/entry.txt (138 characters, within the 160-char gate).
"""

import os

ENTRY = (
    "In 2030, Grandma will scold her robot vacuum over video call "
    "for missing a corner, and it will apologize, redo it, and "
    "ask if she's eaten."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip()
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
