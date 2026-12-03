#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line -- make.fun entry.

Writes a single sales line to /output/entry.txt.

The line is a fixed, deterministic string: no randomness, no clock, no
network, so every run produces byte-identical output.

The pitch sells SPF 100 sunscreen to a vampire ("Count"): an absurd
product for the buyer who needs it least, played dead straight, with
the joke landing in the last few words -- a vampire casts no reflection,
so the mirror's compliment is the punchline. It names the thing, gives
a price ($9.99), a reason (rubs in in seconds, lasts all day) and a
nudge, in 147 characters, inside the 199-character limit.
"""

from pathlib import Path

ENTRY = (
    "SPF 100 sunscreen, one careful owner, yours for $9.99 \u2014 "
    "rubs in in seconds, lasts all day, and Count, the mirror says "
    "you have never looked better."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-199")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
