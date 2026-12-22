"""Entry for make.fun: The Funniest One-Line Excuse Your Printer Gave
for Jamming Again.

Writes one original sentence to /output/entry.txt: a printer explaining
itself after jamming on page 47 of a 48-page boarding pass, and blaming
the ink cartridge it swore was empty.
"""

import os

LINE = "I waited for page 47 of your 48-page boarding pass, then ate it — the cartridge I swore was empty has been full this whole time."

# Gate: entry.txt must be 1 to 160 characters of UTF-8 text, exactly one line.
MAX_CHARS = 160


def main():
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(f"line is {len(LINE)} chars, gate allows 1-{MAX_CHARS}")
    if LINE.strip() == "":
        raise SystemExit("line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be exactly one line")
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {out_path}")


if __name__ == "__main__":
    main()
