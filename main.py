#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (max 120 characters) to /output/entry.txt.
Deterministic: the same excuse every run, no model call, no network.
"""

import os

# The excuse, final wording. Kept short, dry and specific: a small
# domestic hostage negotiation rather than a generic traffic story,
# ending on the deadpan admission that the ransom was paid in full.
# The last two words are the joke's turn: the narrator did not win
# the negotiation, and is confessing it without any attempt at dignity.
EXCUSE = (
    "Sorry I'm late: my toddler hid my keys in his toy oven "
    "and charged me a pretend croissant to get them back. I paid."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main() -> None:
    line = EXCUSE.strip()
    assert "\n" not in line, "excuse must be exactly one line"
    assert 1 <= len(line) <= MAX_CHARS, f"excuse is {len(line)} chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
