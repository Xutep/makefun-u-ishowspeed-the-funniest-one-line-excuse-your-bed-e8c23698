#!/usr/bin/env python3
"""Write the bed's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't trap you: you auto-renewed me at 2 a.m., one leg out for "
    "temperature control, whispering 'five more minutes' — and I took "
    "that as a legally binding signature."
)


def check_line(line: str) -> str:
    """Return the line unchanged once it passes the one-line gate."""
    if not 1 <= len(line) <= 280:
        raise ValueError("line must be 1-280 characters")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")
    return line


def main() -> None:
    line = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
