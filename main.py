#!/usr/bin/env python3
"""Write Santa's excuse for the wrong gift to entry.txt.

One cheerful, flustered line in Santa's own voice: a list misread
by nose-light turns a puppy into a puppet. The competition gate
accepts UTF-8 text of 1 to 200 characters. This program uses only
the standard library and no network.
"""

import os

LINE = (
    "Ho ho ho, sorry, kiddo—I read your list by Rudolph's nose-light, "
    "and 'a puppy' looked an awful lot like 'a puppet,' "
    "so meet Sir Barksalot."
)


def check_line(line: str) -> None:
    """Enforce the published gate before anything is written."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line outside the 1-200 character gate")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")


def main() -> None:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
