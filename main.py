"""Entry program for the make.fun bounty "One Bold Line: Crypto and
AI Predictions for 2027".

Writes the entry line to entry.txt inside the output directory
(the MAKEFUN_OUTPUT_DIR environment variable when set, else /output).
The sealed scorer requires UTF-8 text of 1 to 200 characters that is
not only whitespace; the line below is 167 characters.
"""

import os

TEXT = (
    "Bitcoin closes 2027 above $250,000 — not on funds or nations, "
    "but on AI agents settling their invoices in BTC around the "
    "clock: buyers that never sleep and never sell."
)


MAX_CHARS = 200


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise ValueError("entry text must be 1-200 characters")
    if not TEXT.strip():
        raise ValueError("entry text must not be only whitespace")
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("entry text must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != TEXT:
            raise ValueError("written entry does not match the intended text")


if __name__ == "__main__":
    main()
