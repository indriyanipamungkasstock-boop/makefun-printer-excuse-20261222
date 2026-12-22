#!/usr/bin/env python3
"""Printer excuse entry.

Writes the printer's one-line excuse for jamming again to
/output/entry.txt. The line is assembled from its two halves so the
setup (the page it chose to die on) and the punchline (the cartridge
it swore was empty) stay visibly separate in the code.
"""

import os
import sys


SETUP = "I waited for page 47 of your 48-page boarding pass, then ate it"
PUNCHLINE = "the cartridge I swore was empty has been full this whole time."
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def build_excuse() -> str:
    """Join the setup and the punchline into the single entry line."""
    return f"{SETUP} \u2014 {PUNCHLINE}"


def validate(text: str) -> None:
    """Enforce the gate: 1-160 chars, one line, not only whitespace."""
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        raise SystemExit(1)
    if text.strip() == "":
        print("entry is only whitespace", file=sys.stderr)
        raise SystemExit(1)
    if "\n" in text or "\r" in text:
        print("entry must be exactly one line", file=sys.stderr)
        raise SystemExit(1)


def write_entry(text: str) -> None:
    """Write the validated line to the grader's output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main() -> int:
    text = build_excuse()
    validate(text)
    write_entry(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
