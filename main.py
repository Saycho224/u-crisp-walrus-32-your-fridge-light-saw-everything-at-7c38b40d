#!/usr/bin/env python3
"""Quality Control Rendang — one-line make.fun entry.

Writes the exact entry line (no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "3 a.m.: that's your sister's rendang, you call it 'quality control,' "
    "you'll blame the cat at breakfast \u2014 I lit it so she'd see."
)


def validate(text: str) -> None:
    """Enforce the 1-160 character, single-line gate."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def cross_check_beside() -> None:
    """If an entry.txt sits beside this script, it must match exactly."""
    beside = Path(__file__).resolve().parent / "entry.txt"
    if beside.is_file():
        on_disk = beside.read_bytes()
        if on_disk != ENTRY.encode("utf-8"):
            raise ValueError(
                "entry.txt beside main.py does not match the embedded entry "
                f"({len(on_disk)} bytes on disk, "
                f"{len(ENTRY.encode('utf-8'))} bytes expected, "
                "no trailing newline allowed)"
            )


def main() -> None:
    validate(ENTRY)
    cross_check_beside()

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_bytes(ENTRY.encode("utf-8"))

    # Round-trip check: what landed on disk must be byte-identical,
    # with no trailing newline added by the write.
    written = target.read_bytes()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written entry.txt is not byte-identical to ENTRY")
    validate(written.decode("utf-8"))


if __name__ == "__main__":
    main()
