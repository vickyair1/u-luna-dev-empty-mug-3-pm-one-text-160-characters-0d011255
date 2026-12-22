#!/usr/bin/env python3
"""Write the empty mug's 3 PM text to the entry file."""

import os
import sys

TEXT = '3 PM. Refill me: you charged your phone, refilled your water, and left me empty. I rank below the Wi-Fi, apparently.'


def target_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "/output/entry.txt"


def main():
    path = target_path()
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
