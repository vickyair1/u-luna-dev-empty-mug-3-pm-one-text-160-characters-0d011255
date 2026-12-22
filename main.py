#!/usr/bin/env python3
"""Empty mug, 3 PM — emit the one-line entry text."""
from pathlib import Path
import sys

ENTRY = "3 PM. Refill me: you charged your phone, refilled your water, and left me empty. I rank below the Wi-Fi, apparently."


def emit(dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    emit(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt"))
