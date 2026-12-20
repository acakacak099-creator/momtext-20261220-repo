#!/usr/bin/env python3
"""Writes the entry: one line, a mom's first text after learning to text."""
import os

ENTRY = (
    "HELLO?? It's Mom, I learned texting. Quick, how do I un-send? "
    "Your sister's pregnancy just went to the whole group."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
