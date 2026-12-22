#!/usr/bin/env python3
"""Empty mug at 3 PM: write the single entry line, nothing more.

The entry speaks as the mug itself, left empty on the desk while the
phone got charged and the water bottle got refilled. One text, one
line, at most 160 characters, written verbatim with no trailing
newline so the byte count on disk matches the character count.
"""

import sys
from pathlib import Path

ENTRY = (
    "3 PM. Refill me: you charged your phone, refilled your water, "
    "and left me empty. I rank below the Wi-Fi, apparently."
)

MIN_CHARS = 1
MAX_CHARS = 160
DEFAULT_DEST = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    """Return text unchanged if it satisfies the one-text rules.

    Rules: 1-160 characters, a single line (no newline characters),
    and encodable as UTF-8. Anything else is a build error, raised
    before a single byte reaches the output file.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, without newlines")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def emit(dest: Path, text: str = ENTRY) -> Path:
    """Write the validated entry to dest as UTF-8, no newline added.

    The file is read back after writing and compared byte for byte,
    so a truncated or newline-mangled write fails loudly here rather
    than surfacing as a wrong entry at grading time.
    """
    payload = validate_entry(text).encode("utf-8")
    if dest.is_dir():
        raise IsADirectoryError(f"output path is a directory: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(payload)
    if dest.read_bytes() != payload:
        raise OSError(f"read-back mismatch after writing {dest}")
    return dest


def resolve_dest(argv: list[str]) -> Path:
    """Output path: argv[1] when given, else the default entry path.

    Extra positional arguments are rejected instead of silently
    ignored, so a mistyped invocation cannot write to the wrong file.
    """
    if len(argv) > 2:
        raise ValueError(f"expected at most one argument, got {len(argv) - 1}")
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    return DEFAULT_DEST


def main(argv: list[str] | None = None) -> int:
    args = sys.argv if argv is None else argv
    emit(resolve_dest(args))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
