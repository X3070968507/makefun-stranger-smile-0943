#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt."""

import os

ENTRY = (
    "Somewhere right now, a dog who has never met you is dreaming about "
    "chasing a ball, and in that dream you are the kind stranger who "
    "throws it perfectly every time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
