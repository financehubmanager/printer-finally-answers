#!/usr/bin/env python3
"""The Printer Finally Answers - entry program (program/v1).

Writes the printer's one-line comeback to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable
(e.g. during local testing); the grading sandbox uses /output.
"""

import os
import sys

LINE = "Diagnostic complete: 9,204 pages printed, 2 jams, 1 human. The human is the jam."

def main() -> int:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
