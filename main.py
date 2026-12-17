#!/usr/bin/env python3
"""Print one three-word production outage alert with a parenthetical reason.

The competition gate reads /output/entry.txt and requires UTF-8 text of
1 to 140 characters. The judge additionally rewards an alert of exactly
three words before the parenthesis, so both constraints are checked here
before anything is written: a malformed line fails loudly instead of
quietly producing an invalid entry.
"""

import os
import sys

# Exactly three words, then the reason in parentheses. Two jokes in one
# breath: the restore -- the most rehearsed-sounding move in an incident
# -- turns out to be improvised live, and the parenthesis admits why:
# the backup everyone trusted was never actually tested, only believed
# in. "Is" against "was" keeps it deadpan, like a status page that has
# finally started telling the truth.
ALERT = "Restore Is Improv (the backup was theoretical)"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(alert: str) -> str:
    """Return the alert unchanged, or raise if it breaks the form."""
    line = alert.strip()
    if not line:
        raise ValueError("alert is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("alert must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"alert is {len(line)} characters, over {MAX_CHARS}")
    head, sep, tail = line.partition("(")
    if not sep or not tail.rstrip().endswith(")"):
        raise ValueError("alert needs a parenthetical reason")
    words = head.split()
    if len(words) != 3:
        raise ValueError(f"alert has {len(words)} words before '(', needs 3")
    reason = tail.rstrip()[:-1].strip()
    if not reason:
        raise ValueError("parenthetical reason is empty")
    return line


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt; fall back locally if needed.

    In the grader's sandbox /output exists and is writable. On a plain
    development machine it usually is not, so fall back to ./entry.txt
    rather than crashing -- the printed line is identical either way.
    """
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        return OUTPUT_PATH
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        return fallback


def main() -> int:
    line = validate(ALERT)
    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
