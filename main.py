#!/usr/bin/env python3
"""Write Luis's one-line review of being human to /output/entry.txt.

The joke treats the body as a charming but badly maintained rental:
daily watering (hydration), a landlord-brain that replays embarrassing
moments at 3am, repairs that never come, and knees that pop like
bubble wrap -- hence the two-star rating.
"""
import sys
from pathlib import Path

# Each beat of the rental review, joined below into the single entry line.
OPENING = "Charming rental, terrible landlord:"
MAINTENANCE = "I water it daily,"
REPLAY = "it replays my worst moments at 3am,"
REPAIRS = "no repairs ever,"
KNEES = "knees pop like bubble wrap"
RATING = "★★☆☆☆"

LINE = " ".join((OPENING, MAINTENANCE, REPLAY, REPAIRS, KNEES, RATING))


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
