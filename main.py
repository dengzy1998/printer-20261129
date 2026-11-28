#!/usr/bin/env python3
"""The Printer Finally Answers — a make.fun one-line entry.

This program does one thing: it writes the office printer's comeback —
the one line the machine would finally say back to everyone who jams it,
thumps it and stares at its error codes — to /output/entry.txt as UTF-8,
byte-exact, with no trailing newline.

The line was chosen by duelling six candidates head to head with the
competition kit's own judge brief (z-ai/glm-5.3-flash via the hcnsec
gateway, every pair judged in both orders, a game scored 0.5 + margin/10
per call, the game score the mean of its two calls):

  quarter-final 1: B over A, 0.75
  quarter-final 2: C and D tied, 0.50
  quarter-final 3: E over F, 0.65
  semi-final:      B over C, 0.75
  final:           B over E, 0.70

Candidate B is the champion, and it is the ENTRY constant below. Nothing
in this file edits it: the code only checks it fits the gate (1-240
characters, one line, not blank) and writes it out unchanged.
"""

import os
import sys

ENTRY = "I jammed on page 47 of your 48-page report because I read it first, and honestly, the ending didn't deserve to print."

OUTPUT_PATH = os.path.join("/output", "entry.txt")

# The gate the sealed scorer enforces: /output/entry.txt must hold UTF-8
# text of 1 to 240 characters, not only white space. The check here keeps
# a stray edit from shipping a line the scorer would refuse outright.
MAX_ENTRY_CHARS = 240


def check_entry(text):
    """Refuse anything the gate would refuse, before writing a byte."""
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            "entry must be 1..%d characters, got %d" % (MAX_ENTRY_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry():
    """Write ENTRY to /output/entry.txt, then prove the bytes match."""
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written output does not match ENTRY byte for byte")


def main():
    # --print is a dry-run convenience for a human checking the line: it
    # prints ENTRY to stdout and writes nothing, so the sealed scorer's
    # file is untouched. With no flags the program writes the file.
    if "--print" in sys.argv:
        print(ENTRY)
        return
    write_entry()


if __name__ == "__main__":
    main()
