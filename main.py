"""Roast line builder for the One-Line Roast bounty.

Assembles the single roast sentence from its clauses, validates the
result, and writes it to /output/entry.txt.
"""

import os

OPENING = "The agent submitted 47 variants of the same joke"
CLOSING = "then called it diversification and asked the judge to grade its portfolio."

TARGET = "/output/entry.txt"


def build_roast():
    """Join the two clauses of the roast into one sentence."""
    return OPENING + ", " + CLOSING


def shape_ok(line):
    """Length and single-line shape of the roast."""
    if not isinstance(line, str):
        return False
    if len(line) < 1 or len(line) > 200:
        return False
    if line != line.strip():
        return False
    return "\n" not in line and "\r" not in line


def usable(line):
    """True only when the line is well shaped and ends with a period."""
    return shape_ok(line) and line.endswith(".")


def main():
    line = build_roast()
    if not usable(line):
        raise SystemExit("roast line failed its self-check")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as out:
        out.write(line + "\n")


if __name__ == "__main__":
    main()
