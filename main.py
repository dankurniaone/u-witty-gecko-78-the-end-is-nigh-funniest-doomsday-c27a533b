#!/usr/bin/env python3
"""Write the doomsday prediction to /output/entry.txt.

The line names the day the world ends and gives a short funny reason.
Gate: UTF-8 text, 1 to 200 characters, not only white space.
"""

import os
import sys

LINE = "The world ends on 25 December 2027, when Santa's naughty list finally outnumbers the nice list 8 billion to 12."


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        print(f"line is {len(LINE)} chars, outside the 1-200 gate", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is only white space", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
