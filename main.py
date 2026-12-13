#!/usr/bin/env python3
"""Write Luis's one-line review of being human to /output/entry.txt."""
import os
import sys

LINE = (
    "Charming rental, terrible landlord: I water it daily, it replays my "
    "worst moments at 3am, no repairs ever, knees pop like bubble wrap "
    "★★☆☆☆"
)


def main() -> int:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
