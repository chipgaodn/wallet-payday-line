#!/usr/bin/env python3
"""Write one honest line: a wallet speaks the day after payday.

Deterministic: the same single line is written on every run.
"""
import os

LINE = (
    "Payday was yesterday and I've already covered rent, a $312 electric "
    "bill, and a Steam sale \u2014 I'm a wallet, not a magician, and by "
    "Tuesday I'll be holding your bus fare."
)


def validate(line: str) -> None:
    """Raise ValueError if a line violates the gate (1-200 chars, one line)."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line length {len(line)} out of range 1-200")
    if line.strip() != line:
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, out_path)

    # Read back and confirm exactly what the grader will see.
    with open(out_path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
