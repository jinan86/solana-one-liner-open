"""The Solana One-Liner Open — make.fun entry.

Writes a single line of copy pitching the Solana network to someone who
has never used it, to /output/entry.txt (or $OUTPUT_DIR/entry.txt when
testing locally).

Deterministic, no network, reads no files outside this repository.
"""

import os
import sys

# The one-liner. One sentence, one line, punch at the end.
# Names something real the network does well (sub-second settlement at
# thousands of transactions a second), stays specific and a little
# surprising, and is about the network itself — no coin, no price, no
# promised return, plain words throughout.
LINE = (
    "On Solana, your payment settles in a blink — "
    "and the network repeats that trick thousands of times every second."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Gate: one line, 1-160 characters, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} cap"
        )


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
