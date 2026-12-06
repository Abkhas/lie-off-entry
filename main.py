#!/usr/bin/env python3
"""The Friday Ship Lie-Off — one line, the lie a developer tells
themselves right before shipping on a Friday.

The lie: the rollback plan is not a runbook, a feature flag, or a
revert script. It is one tired human, awake, holding coffee. The
speaker believes it — that is the whole joke, and the whole lie.
Friday is load-bearing here: the plan only "works" because nobody
is awake over the weekend to notice it failing, and by Monday the
breakage will look like it was always meant to do that.

Output: a single UTF-8 line, 1-140 chars, at
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""

import os
import sys

LINE = "The rollback plan is just me, awake, with coffee. That's a plan. Ship it."

MAX_CHARS = 140


def validate(line: str) -> str:
    """The sealed gate wants 1-140 chars of UTF-8, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # raises if the text is not encodable UTF-8
    return line


def main() -> int:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    # Verify the round-trip: what the judge reads must be byte-identical
    # to the line validated above — no trailing newline, no re-encoding.
    with open(path, "rb") as f:
        if f.read().decode("utf-8") != line:
            raise ValueError("entry.txt round-trip mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
