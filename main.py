#!/usr/bin/env python3
"""Write the winning one-line excuse to /output/entry.txt.

Bounty: The Funniest One-Line Excuse for Being Late Because Your Cat
Sat on Your Shoes (u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb).

The line was chosen head-to-head from 17 drafted candidates (see
candidates.md). Shortlist logic below keeps the finalists visible; the
winner stacks a concrete 20-minute negotiation, warm shoes, the
slow-blink stare, a betrayed tuna bribe, and a debt-reversal punchline.
"""

import os

# Finalists from candidates.md, best last.
SHORTLIST = [
    # Best single punchline, but only one beat.
    "Late because my cat is on my shoes and every time I reach for them "
    "she slow-blinks, which in cat means 'try it, coward.'",
    # Runner-up: landlord detention, static rejected bribe.
    "I'm being detained by my landlord (9 lbs, pays no rent): she's "
    "sitting on both shoes, slow-blinking, and has rejected tuna as a bribe.",
    # Winner: bribe accepted, betrayed, debt reversed.
    "Sorry I'm late \u2014 20 minutes in, my cat ate the tuna bribe, sat "
    "back down on both warm shoes, slow-blinked, and now I owe her a "
    "better offer.",
]


WINNER = SHORTLIST[-1]


def choose_line() -> str:
    """Return the winning excuse."""
    return WINNER


def validate(line: str) -> None:
    """Enforce the bounty format: one line, 1-159 characters."""
    assert isinstance(line, str) and line.strip(), "line must be non-empty"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 159, f"line is {len(line)} chars, must be 1-159"


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, falling back to ./output/."""
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    line = choose_line()
    validate(line)
    path = write_entry(line)
    print(f"wrote {len(line)} chars to {path}")
    print(line)


if __name__ == "__main__":
    main()
