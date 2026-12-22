#!/usr/bin/env python3
"""One-line excuse for wearing pajamas all day."""

import os
import sys

LINE = (
    "Grandma video-called at nine, said my striped pajamas made me look "
    "rested and employed; I'm not changing and making her a liar."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if len(line.encode("utf-8")) > 140:
        raise ValueError(
            f"entry must be at most 140 bytes, got {len(line.encode('utf-8'))}"
        )


def main() -> int:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(f"chars={len(LINE)} bytes={len(LINE.encode('utf-8'))} -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
