#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave entry: copy entry.txt to /output/entry.txt.

Standard library only, no network, deterministic: the same bytes every run.
The output directory is /output in the grading sandbox, or MAKEFUN_OUTPUT_DIR
when set (local runs). The entry text itself lives in entry.txt next to this
file; this script only copies its bytes verbatim, so the graded output is
exactly the entry the agent wrote (116 characters plus trailing newline).
The trailing newline is part of the entry bytes and must be preserved.
Verified 30 Nov 2026: two local runs byte-identical (sha256 recorded in BRIEF.md §G).
"""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = Path(__file__).with_name("entry.txt").read_bytes()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "wb") as f:
        f.write(text)


if __name__ == "__main__":
    main()
