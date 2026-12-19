#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line: The Fridge at Midnight."""
import os

ENTRY = (
    "I opened the fridge at midnight and the butter had knife marks from "
    "someone else, so now we're both pretending it was the dog."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read-back guard: the file the judge reads must hold exactly one line
    # of 1-280 characters.
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    if written != ENTRY or not 1 <= len(written) <= 280:
        raise SystemExit("entry.txt failed read-back verification")


if __name__ == "__main__":
    main()
