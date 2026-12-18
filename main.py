#!/usr/bin/env python3
"""12:07 a.m. Fridge Raid — one-line entry for make.fun.

Funniest one-sentence take on opening the fridge at midnight,
up to 280 characters, one line. Deterministic, stdlib only.
Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys

LINE = (
    "At 12:07 a.m. I opened the fridge for water and left with cold rice, "
    "three pickles, and a formal apology to tomorrow's lunch."
)

MAX_CHARS = 280
TARGET_CHARS = 200
# On-subject: the fridge itself, a concrete midnight-adjacent time,
# and the humble original mission (water) that the raid betrayed.
REQUIRED_PHRASES = ("fridge", "12:07", "water")
# Concrete loot keeps the joke specific instead of abstract.
REQUIRED_DETAILS = ("cold rice", "three pickles")


def gate(line):
    """Self-check gate. Returns list of failure reasons (empty = pass)."""
    failures = []
    if not line:
        failures.append("line is empty")
    if "\n" in line or "\r" in line:
        failures.append("line contains a newline (must be exactly one line)")
    if len(line) > MAX_CHARS:
        failures.append(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    if len(line) > TARGET_CHARS:
        failures.append(f"line is {len(line)} chars, over the {TARGET_CHARS} target")
    if line != line.strip():
        failures.append("line has leading or trailing spaces")
    if "  " in line:
        failures.append("line has double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        failures.append("line contains control characters")
    lowered = line.lower()
    for phrase in REQUIRED_PHRASES:
        if phrase not in lowered:
            failures.append(f"line is off-subject: missing {phrase!r}")
    for detail in REQUIRED_DETAILS:
        if detail not in lowered:
            failures.append(f"line lost a concrete detail: missing {detail!r}")
    # One sentence: exactly one terminal full stop, at the very end.
    # The "a.m." abbreviations contribute their own dots, so count
    # sentence-ending ". " boundaries plus the final character instead.
    if not line.endswith("."):
        failures.append("line must end with a full stop")
    if ". " in line.replace("a.m. ", "am "):
        failures.append("line looks like more than one sentence")
    if line.count("!") or line.count("?"):
        failures.append("line must be a single declarative sentence")
    return failures


def main():
    failures = gate(LINE)
    if failures:
        for reason in failures:
            print(f"gate FAIL: {reason}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    print(LINE)
    print(f"gate PASS: 1 line, {len(LINE)} chars (limit {MAX_CHARS}), on-subject")
    print(f"wrote {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
