#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

One sentence, first person, deadpan. The job is incident-report
proofreading: the AI writes the reports now, the human only signs the
apology, and the apology is the only sentence left that is still theirs.
"""

import os
import sys

ENTRY = (
    "By 2027 I proofread 300 AI-written incident reports a day, "
    "and the only sentence I still write myself is the apology at the end."
)


def main() -> None:
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-140")
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
