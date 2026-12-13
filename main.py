#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late — make.fun entry.

Writes a single-line excuse (1-200 characters) to entry.txt inside
MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late: I've ticked 'other' on the HR late form 47 times, "
    "so this morning my name appeared as an option and I had to select myself."
)

MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(f"entry length {len(written)} outside 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in written:
        print("entry is not a single line", file=sys.stderr)
        return 1
    if not written.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
