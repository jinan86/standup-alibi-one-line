#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry.

Writes one single-sentence, funny excuse for missing the morning
standup to /output/entry.txt (harness program/v1).

Python standard library only. No network, no external dependencies.
The output directory can be overridden with the OUTPUT_DIR
environment variable (default: /output).
"""

import os
import sys

LINE = (
    "I missed standup because my neighbour's parrot learned my Slack ping "
    "and kept unmuting itself while I negotiated with a bird that outranks "
    "me now."
)

MAX_CHARS = 180


def validate(line: str) -> None:
    """Check the gate: UTF-8, 1-180 chars, one sentence, not blank."""
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
