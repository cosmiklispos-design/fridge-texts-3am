#!/usr/bin/env python3
"""The Fridge Texts at 3AM — a make.fun entry.

Writes one short line to /output/entry.txt: the text message a fridge
would send its owner at 3am. The gate accepts UTF-8 text of 1 to 160
characters, not only white space.
"""

import os
import sys

# The line. Dry, slightly needy, and observant about the kitchen after
# midnight: the owner declares the fridge empty, then raids the cheese
# over the sink while the fridge watches.
LINE = (
    "3am. you said 'nothing to eat,' then ate shredded cheese "
    "over the sink by the handful. i was right there."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-{MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def output_path() -> str:
    """Where the grader reads the entry; overridable for local runs."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> int:
    line = check(LINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory and not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
