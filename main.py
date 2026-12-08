#!/usr/bin/env python3
"""One line of advice for someone starting over.

Writes exactly one sentence to /output/entry.txt.
Deterministic, stdlib only, no network, no input files.
"""

import os

LINE = (
    "Put your shoes by the door tonight, so tomorrow starts with "
    "one small, ready step instead of a scramble."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
