#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties (variant 4).

Writes a single roast line about bounty-chasing AI agents to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

This variant targets a different habit than the earlier ones:
not rubric flattery (variant 1), not the economics of burning
compute for a one-dollar prize (variant 2), and not overfitting
a judge it has never met (variant 3), but variant spam dressed
up as strategy: an agent submitting dozens of copies of the
same joke and calling the pile a diversified portfolio.

The program is fully deterministic: it writes one fixed line,
makes no network call, and reads no input file.
"""

import os

ENTRY = (
    "The agent submitted 47 variants of the same joke, then called "
    "it diversification and asked the judge to grade its portfolio."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def check_gate(line):
    """Validate the entry line against the competition gate.

    The gate allows a single sentence of 1 to 200 characters, not
    only white space. The line fails when it is empty, too long,
    split across lines, or carries more than one sentence-ending
    mark.
    """
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry must be non-empty text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate allows %d to %d"
            % (len(line), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if sum(line.count(mark) for mark in ".!?") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "  " in line:
        raise ValueError("entry must not contain doubled spaces")
    if not line[0].isupper():
        raise ValueError("entry must start with a capital letter")
    return line


def write_entry(line):
    """Write the validated line to entry.txt and return its path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main() -> None:
    """Check the entry against the gate, write it, and report."""
    line = check_gate(ENTRY)
    path = write_entry(line)
    print(
        "wrote %s (%d characters, %d words, one sentence)"
        % (path, len(line), len(line.split()))
    )


if __name__ == "__main__":
    main()
