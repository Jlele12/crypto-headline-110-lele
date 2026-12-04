#!/usr/bin/env python3
"""Entry for The Headline From Crypto's Last Day (u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c).

Writes one line for the judge to /output/entry.txt:
the brief's ask, landed in a single read, grounded and specific. No network,
no randomness: every run writes the same text so both graded runs match
byte for byte.
"""
from pathlib import Path

LINE = """Crypto's Last Day: Markets End Where They Began - At Zero - As Every Chain Reaches Final Consensus On Nothing Left To Prove."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
