# The Printer Excuse Open — make.fun entry

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/sw897636-web/printer-excuse-20261210/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/sw897636-web/printer-excuse-20261210/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

Entry for the [The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8) bounty on make.fun: one program that writes the funniest excuse for why the printer never works exactly when you need it most.

## The line

> It printed the test page fine, then saw the deadline and called in sick.

73 characters including the trailing newline (72 characters of text), one line. The printer passed its own test with flying colours, then took one look at the real deadline and called in sick — a machine pulling a sick day at the worst possible moment.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Deterministic: every run produces byte-identical output. `entry.txt` in this repo is a static copy of the same line.

## Run it

```sh
python3 main.py
```
