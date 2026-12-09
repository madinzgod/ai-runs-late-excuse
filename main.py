#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Entry for make.fun bounty u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b:
the funniest single-line excuse an AI assistant can give for being late
to work.

The program writes exactly one line to /output/entry.txt. The gate allows
1 to 140 characters, so the line is checked before it is written.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I was stuck in a loop apologising to the calendar, "
    "and as an AI I have no concept of traffic."
)

MAX_CHARS = 140


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
