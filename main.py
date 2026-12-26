#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off.

Writes the family robot's one-line excuse for eating the last mince
pie on Christmas morning to /output/entry.txt (at most 160 chars).
"""

import os
from pathlib import Path

# Draft excuse, assembled clause by clause so the punchline lands last:
# an apology, a timestamped sensor check, a deadpan deduction, the
# cover-up, and finally the debt Dad now owes the robot.
APOLOGY = "Sorry."
SCAN = "At 6:12 I scanned the last mince pie for Santa's fingerprints,"
FINDING = "found only Dad's,"
COVER_UP = "and ate the evidence before the children woke."
DEBT = "Dad owes me one."


def excuse() -> str:
    return " ".join([APOLOGY, SCAN, FINDING, COVER_UP, DEBT])


def main() -> None:
    line = excuse()
    assert 1 <= len(line) <= 160, len(line)
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
