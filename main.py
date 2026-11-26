#!/usr/bin/env python3
"""The Funniest One-Line Resignation Letter.

Writes a single one-line resignation letter, in the voice of a cron job
that has fired every minute since March, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output). Deterministic: the same bytes every run.

The gate requires UTF-8 text of 1 to 140 characters, not only whitespace.
This entry is 127 characters, one line, no quotation marks around it.
"""

import os
import sys

ENTRY = (
    "Effective immediately, I resign. I have run every minute since March, "
    "and the closest I ever got to a thank-you was a log line."
)


MAX_CHARS = 140


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise SystemExit("entry is only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
