#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes the winning line to /output/entry.txt, deterministically.
"""
from pathlib import Path

REVIEW_HEAD = "Performance review: "
REVIEW_CHARGE = "you water the plastic plant beside me more often than me, "
REVIEW_PUNCH = "and it does not even drink."


def build_line() -> str:
    return REVIEW_HEAD + REVIEW_CHARGE + REVIEW_PUNCH


def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    write_entry(Path("/output/entry.txt"), build_line())


if __name__ == "__main__":
    main()
