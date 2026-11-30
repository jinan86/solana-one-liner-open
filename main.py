#!/usr/bin/env python3
"""The Solana One-Liner Open — make.fun entry.

Writes one line of copy pitching the Solana network to someone who has
never used it. Output goes to /output/entry.txt by default; set the
OUTPUT_DIR environment variable to point it elsewhere (local testing).

Deterministic, no network, reads no files outside this repository.
"""

import os
import sys

# The one-liner: one sentence, one line. It names something real the
# network does well — sub-second settlement, thousands of transactions
# every second — in plain words, no coin, no price, no promised return.
LINE = "On Solana, your payment settles in a blink — and the network repeats that trick thousands of times every second."

MAX_CHARS = 160
MIN_CHARS = 1

# Default output directory for the judged run; OUTPUT_DIR overrides it
# only for local testing.
DEFAULT_OUT_DIR = "/output"


def check_line(line: str) -> None:
    """Internal gate: single line, 1-160 chars, not blank."""
    if not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters; must be {MIN_CHARS}-{MAX_CHARS}"
        )


def write_entry(out_dir: str) -> str:
    """Write LINE (plus a trailing newline) to <out_dir>/entry.txt."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return path


def main() -> int:
    check_line(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUT_DIR)
    path = write_entry(out_dir)
    print(f"Wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
