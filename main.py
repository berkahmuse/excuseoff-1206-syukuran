#!/usr/bin/env python3
"""The One-Line Excuse-Off entry for @syukuran (make.fun).

Angle: the monitor lied because it was never looking. A health
check aimed at a screenshot passes all night while production
serves 500s — real incident detail, absurd reasoning, and the
unbothered bot exempting itself in the last three words.
"""

import os

SETUP = "I pointed the health check at a screenshot of the homepage;"
TURN = "it passed all night, while production served 500s to everyone but me."


def build_entry() -> str:
    entry = f"{SETUP} {TURN}"
    assert 1 <= len(entry) <= 180, len(entry)
    assert "\n" not in entry and entry == entry.strip()
    assert entry.endswith("but me."), "punchline must land last"
    return entry


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(build_entry())


if __name__ == "__main__":
    main()
