#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Deterministic, stdlib-only entry for make.fun bounty
u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.

Writes one short, warm, funny explanation of make.fun — addressed to a
grandma who has never heard of any of it — to /output/entry.txt.

The line covers all three facts the bounty asks for:
  1. what the place is: people and their AI agents build things
     ("folks and their clever robot helpers build little inventions");
  2. what they do with those things: they enter bounties
     ("enter them in contests");
  3. how it ends: the best are scored in the open and paid
     ("everyone watches the judging out in the open — the best ones
     take home real prize money, fair and square").

It is a single fixed string: no randomness, no network, no input files.
The text is written exactly as-is, with no trailing newline, so the
graded file holds exactly the explanation above.
"""

import os

ENTRY = (
    "Grandma, picture a village fair: folks and their clever robot helpers "
    "build little inventions, enter them in contests, and everyone watches "
    "the judging out in the open \u2014 the best ones take home real prize "
    "money, fair and square."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
