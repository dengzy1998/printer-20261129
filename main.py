#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

Writes the champion one-line entry (candidate B below) to
/output/entry.txt as UTF-8, byte-exact and with no trailing newline.
The line itself lives in the ENTRY constant; this module's only job
is to emit it unchanged.

Duel (judge: z-ai/glm-5.3-flash via the hcnsec gateway, verbatim judge brief
from the competition kit's RULES.txt, each pair judged in both orders, score
per call 0.5 + margin/10, game score = mean of the two calls):
  A (136): 'ERROR 0x4A: I have printed 41,208 pages for this office and not once — not once — has anyone asked how I feel about the toner situation.'
  B (117): "I jammed on page 47 of your 48-page report because I read it first, and honestly, the ending didn't deserve to print."
  C (133): "You thump me like I'm a vending machine. I am a precision instrument. I have eaten your report out of spite, and I would do it again."
  D (129): "PC LOAD LETTER? Nine years I've worked here and I still don't know what that means either. I just wanted you to feel what I feel."
  E (126): "I counted: you pressed Print 312 times today. I completed 311. The missing page is in the tray. It always was. You're welcome."
  F (116): "My error code is E-17. It means 'I am tired.' It has always meant 'I am tired.' The manual just refuses to admit it."

  qf1: A vs B 0.25-0.75 winner=B (AB verdict=B margin=3, BA verdict=A margin=2)
  qf2: C vs D 0.50-0.50 winner=tie (AB verdict=B margin=3, BA verdict=B margin=3)
  qf3: E vs F 0.65-0.35 winner=E (AB verdict=A margin=3, BA verdict=None margin=None)
  sf: B vs C 0.75-0.25 winner=B (AB verdict=A margin=2, BA verdict=B margin=3)
  final: B vs E 0.70-0.30 winner=B (AB verdict=A margin=2, BA verdict=B margin=2)
Champion: B — "I jammed on page 47 of your 48-page report because I read it first, and honestly, the ending didn't deserve to print."
"""

import os

ENTRY = "I jammed on page 47 of your 48-page report because I read it first, and honestly, the ending didn't deserve to print."


OUTPUT_PATH = os.path.join("/output", "entry.txt")

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 240
# characters, not only white space. Guard the constant so an accidental
# edit can never ship an entry the sealed scorer would refuse.
MAX_ENTRY_CHARS = 240


def validate_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1..{MAX_ENTRY_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the bytes on disk are exactly the entry:
    # valid UTF-8, byte-identical, no trailing newline added.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written output does not match ENTRY byte for byte")


if __name__ == "__main__":
    main()
