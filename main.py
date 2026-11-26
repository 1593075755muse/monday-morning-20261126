#!/usr/bin/env python3
"""Write one Monday morning joke to /output/entry.txt.

Pure Python 3 standard library. No network, no files read, no randomness:
both runs write identical bytes.

Run:  MAKEFUN_OUTPUT_DIR=out python3 main.py   ->  out/entry.txt
"""

import os

JOKE = (
    "Monday is the only day my alarm and I agree on something: neither "
    "of us wants to be awake."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE)


if __name__ == "__main__":
    main()
