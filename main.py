#!/usr/bin/env python3
"""Write one line of advice for someone starting over."""

import os
from pathlib import Path

ENTRY = (
    "Make today kindly finishable: drink water, clear one corner, walk "
    "ten minutes, then repeat tomorrow."
)


def validate(line: str) -> None:
    """Ensure the advice fits the 1-120 character gate as one sentence."""
    if line != line.strip():
        raise ValueError("advice must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("advice must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"advice must be 1-120 characters, got {len(line)}")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("advice must not contain links")
    lowered = line.lower()
    if any(cliche in lowered for cliche in ("journey", "chapter", "silver lining")):
        raise ValueError("advice must avoid journey/chapter/silver-lining cliches")
    # Exactly one sentence-ending mark, and it must end the line.
    terminators = [char for char in line if char in ".!?"]
    if terminators != ["."] or not line.endswith("."):
        raise ValueError("advice must be exactly one sentence ending in a period")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (ENTRY + "\n").encode("utf-8")
    entry_path.write_bytes(expected)
    # Read back and compare byte-for-byte so a truncated or altered
    # write fails loudly instead of silently shipping a bad entry.
    if entry_path.read_bytes() != expected:
        raise RuntimeError("entry.txt read-back did not match the advice line")
    print(ENTRY)


if __name__ == "__main__":
    main()
