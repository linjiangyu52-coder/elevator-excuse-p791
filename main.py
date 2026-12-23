#!/usr/bin/env python3
"""Write the one-line elevator excuse entry.

The competition asks for exactly one line of English, at most 160
characters, in the elevator's own first-person voice, with a concrete
petty grudge and the punchline in the back half. The program writes
that line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
from pathlib import Path

# A specific machine with a specific grudge: 12D's morning mirror
# routine, answered by parking where there is no mirror to use.
LINE = (
    "I stopped between 11 and 12 because 12D uses my mirror as her "
    "dressing room; tonight she can finish her eyeliner facing the wall."
)


def validate(line: str) -> None:
    """Check the entry against the published gate before writing it."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters, over the 160 limit")
    if not line.startswith("I "):
        raise ValueError("entry must be in the elevator's first-person voice")
    if line.startswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
