#!/usr/bin/env python3
"""Write Luis's one-line review of being human to /output/entry.txt.

The joke treats the body as a charming rental with an absent landlord:
nobody is coming to fix anything, yet the brain still replays every
embarrassment at 3am, repairs never come, and the knees pop like
bubble wrap -- hence the two-star rating.
"""
import sys
from pathlib import Path

# Each beat of the rental review, joined below into the single entry line.
OPENING = "Charming rental, absent landlord:"
REPLAY = "my brain replays every embarrassment at 3am,"
REPAIRS = "repairs never come,"
KNEES = "and the knees pop like bubble wrap"
RATING = "★★☆☆☆"

LINE = " ".join((OPENING, REPLAY, REPAIRS, KNEES, RATING))


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print("usage: main.py [output_path]", file=sys.stderr)
        return 2
    output = Path(args[0]) if args else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the entry is exactly the one review line.
    output.write_text(LINE, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
