#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one razor-sharp, single-line excuse (at most 200 characters) for
skipping a pointless work meeting to /output/entry.txt.

Deterministic: no input, no network, no randomness, no clock. The same
line is written on every run, so the output is byte-identical each time.
"""

import os
import sys

# One line, 117 characters. The joke is the trap itself: the only meeting
# worse than the one you are skipping is the meeting about meetings.
EXCUSE = (
    "Sorry, I have to skip \u2014 I'm stuck in a meeting about why we "
    "have too many meetings, and it's running 40 minutes over."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = EXCUSE.strip()
    if not text or len(text) > 200:
        print(f"entry invalid: {len(text)} characters", file=sys.stderr)
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
