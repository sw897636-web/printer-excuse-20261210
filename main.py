"""The Printer Excuse Open — make.fun entry.

Writes one excuse line to /output/entry.txt: the funniest reason the
printer never works exactly when you need it most.

The line: the printer is not broken at all — it saw the deadline
coming and took PTO, a machine filing for leave like an employee
ducking out of work, delivered in the clipped defensive voice of
someone standing in front of a dead printer.
"""

import os

LINE = "It's not broken, it saw the deadline and took PTO."


def main() -> None:
    # Sealed gate: UTF-8, one line, 1-160 characters. Fail loudly here
    # rather than shipping an entry the gate would score 0.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert "\n" not in LINE, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
