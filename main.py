#!/usr/bin/env python3
"""Write one line to entry.txt: the comment a developer left above
fragile production code. Stdlib only, no network, deterministic."""

import os
import sys

LINE = "// Do not touch this. It only works because a bug in the billing service cancels the bug in this one."

MAX_CHARS = 200


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the 200 limit")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
