#!/usr/bin/env python3
"""Fridge dating profile: writes the entry line to entry.txt.

The gate wants UTF-8 text of 1-200 characters, one line, not only
white space. This program checks those rules itself, writes the
line, then reads it back and compares byte for byte.
"""
import os
import sys
from pathlib import Path

LINE = (
    "Cooks never, loyal forever: I hold four mustards, one egg, and "
    "leftovers older than their last relationship \u2014 swipe right, "
    "they never throw anything away, including you."
)
LIMIT = 200


def validate(text: str) -> None:
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"line is {len(text)} chars, gate allows 1-{LIMIT}")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if not text.strip():
        raise SystemExit("line must not be only white space")
    if "http://" in text or "https://" in text:
        raise SystemExit("line must not contain links")


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise SystemExit("read-back mismatch")
    print(f"{len(LINE)}/{LIMIT} chars, {len(payload)} bytes -> {target}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
