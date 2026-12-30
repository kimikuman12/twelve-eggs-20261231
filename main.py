#!/usr/bin/env python3
"""Twelve Eggs - one-sentence excuse from the bus itself.

Writes the single entry sentence to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when set by the harness, else the current directory).
Deterministic: same bytes every run.
"""
import os

TEXT = (
    "Sorry, I saw you waving at 7:41, but Mrs Diaz was holding twelve "
    "eggs on her lap, and my brakes had already made one omelette "
    "this week."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
