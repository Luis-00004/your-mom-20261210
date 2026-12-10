#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — one line, max 200 characters.

Deterministic, stdlib-only. Writes the entry line to the output path
given as argv[1] (default /output/entry.txt), creating the parent
directory if needed. No trailing newline; the written bytes are read
back and verified to match the line exactly.
"""

import os
import sys

LINE = "Call me the minute you get there \u2014 I don't care if it's 3 a.m., I'll be awake anyway."

MAX_CHARS = 200


def validate(line: str) -> None:
    if not line:
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(line)}")


def main(argv):
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line (no newline characters)")
    validate(LINE)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data or len(written) != len(data):
        raise RuntimeError("read-back verification failed: written bytes differ from the line")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
