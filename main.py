#!/usr/bin/env python3
"""Write one original one-line office joke to /output/entry.txt.

Gate (from the kit): the file must be UTF-8 text of 1 to 199 characters,
a single line, and not only whitespace. The assertions below enforce the
same gate before the file is written.
"""

import os

ENTRY = "I fixed the office printer myself, and now it only jams when my boss is watching."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY

    # Gate assertions, matching the kit exactly.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline


if __name__ == "__main__":
    main()
