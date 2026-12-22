#!/usr/bin/env python3
"""The empty mug speaks at 3 PM."""
import sys
from pathlib import Path

MUG_TEXT = (
    "3 PM. Refill me: you charged your phone, refilled your water, "
    "and left me empty. I rank below the Wi-Fi, apparently."
)


def output_path(argv):
    return Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")


def write_entry(path):
    folder = path.parent
    folder.mkdir(parents=True, exist_ok=True)
    payload = MUG_TEXT.encode("utf-8")
    path.write_bytes(payload)


def main(argv=None):
    write_entry(output_path(sys.argv if argv is None else argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
