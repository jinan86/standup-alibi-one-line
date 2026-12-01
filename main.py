#!/usr/bin/env python3
"""Standup Alibi Sprint — one-line excuse for missing standup.

Builds a single funny sentence out of four short fragments and writes
it to <output_dir>/entry.txt (default /output, overridable via the
OUTPUT_DIR environment variable).

Standard library only; no network access, no arguments needed.
"""

import os
import sys

# The alibi, split into fragments so each beat of the joke is visible
# and editable on its own. Joined with single spaces; the final fragment
# carries the only full stop, so the result is exactly one sentence.
FRAGMENTS = (
    "I missed standup because",  # setup: the missed meeting
    "my neighbour's parrot",  # culprit: an animal, not the speaker
    "learned my Slack ping and kept unmuting itself",  # the mischief
    "while I negotiated with a bird that outranks me now.",  # punchline
)

MAX_CHARS = 180


def build_sentence() -> str:
    """Assemble the entry sentence from its fragments."""
    return " ".join(FRAGMENTS)


def check(sentence: str) -> None:
    """Enforce the competition gate: 1-180 chars, one line, one sentence."""
    if not sentence.strip():
        raise ValueError("entry must not be blank")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(sentence)} chars, over the {MAX_CHARS} limit"
        )
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    sentence = build_sentence()
    check(sentence)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(sentence + "\n")
    except OSError as exc:
        # Fail loudly instead of silently producing no entry file.
        print(f"error: could not write entry to {out_dir}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(sentence)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
