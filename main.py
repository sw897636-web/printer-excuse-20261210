#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun entry.

Writes one line (1-160 characters): the funniest excuse for why the
printer always quits at the worst possible moment.
"""

import os

LINE = "It printed the test page fine, then saw the deadline and called in sick."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
