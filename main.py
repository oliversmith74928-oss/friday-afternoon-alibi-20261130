#!/usr/bin/env python3
"""The Friday Afternoon Alibi: write one excuse line to entry.txt.

Standard library only. Reads MAKEFUN_OUTPUT_DIR from the environment
and writes the entry there; never writes into the repository directory.
"""
import os

EXCUSE = (
    "I deleted the production database at 4:47 p.m. on a Friday, so I have "
    "filed the restore under Monday and am now quietly updating my resume."
)


def main():
    # Gate: one line, 1-160 characters, not only whitespace.
    if not (1 <= len(EXCUSE) <= 160):
        raise SystemExit("excuse must be 1-160 characters, got %d" % len(EXCUSE))
    if "\n" in EXCUSE or "\r" in EXCUSE or not EXCUSE.strip():
        raise SystemExit("excuse must be a single non-blank line")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
