#!/usr/bin/env python3
"""One Word for Monday — entry 2.

Writes the replacement word for Monday to /output/entry.txt.
The gate requires UTF-8 text of 1 to 20 characters, not only whitespace.
"""

from pathlib import Path

WORD = "Zoriday"

# The sealed gate accepts 1-20 characters of UTF-8 text, not only whitespace.
assert 1 <= len(WORD) <= 20 and WORD.strip() == WORD and " " not in WORD


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(WORD, encoding="utf-8")
    # Read back what was written so a failed or partial write is loud.
    assert entry_path.read_text(encoding="utf-8") == WORD


if __name__ == "__main__":
    main()
