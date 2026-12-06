#!/usr/bin/env python3
"""One line: who earns more by 2027 — AI agents or humans?

The program answers the bounty question with a single sentence that takes
a clear side (AI agents) and gives one concrete mechanism for the pick:
agents bill by the outcome, not the hour, and work around the clock.

It writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and validates it against the gate: 1-280 UTF-8 characters, one line only.
"""

import os
import sys

MAX_CHARS = 280

# The line is assembled from three parts so each part can be checked on
# its own: the verdict, the mechanism, and the punch.
WHEN = "By 2027, AI agents will out-earn humans:"
MECHANISM = (
    "one agent closes a thousand deals a day while its owner sleeps, "
    "charges by the outcome instead of the hour"
)
PUNCH = "and never asks for a raise, a weekend, or a visa."


def build_line() -> str:
    """Compose the single entry line."""
    return " ".join([WHEN, MECHANISM, PUNCH])


def validate(line: str) -> None:
    """Fail loudly if the line breaks the gate."""
    if not line or not line.strip():
        raise ValueError("entry line is empty")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    chars = len(line)
    if chars > MAX_CHARS:
        raise ValueError(f"entry is {chars} chars, over the {MAX_CHARS} cap")


def main() -> int:
    line = build_line()
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
