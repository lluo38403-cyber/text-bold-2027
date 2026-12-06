"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: one line, at most 180 characters. Basis: Bold, checkable, dated: an AI agent holding 1,000 BTC by June 2027, with a falsifiable legal consequence attached.
"""

import os

ENTRY = 'By June 2027 an AI agent will hold 1,000 BTC in a wallet no human can move, and the first lawsuit over who owns its trades will still be waiting for a judge.'

assert ENTRY.strip() and "\n" not in ENTRY
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
