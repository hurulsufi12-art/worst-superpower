"""Worst Superpower — make.fun bounty u-suroto-worst-superpower-461dcdbe.

Writes one line inventing the most useless superpower to /output/entry.txt.

Gate (RULES.txt): the file must be UTF-8 text of 1 to 140 characters, not
only white space. This program validates the line against that gate BEFORE
writing anything; on failure it exits non-zero and writes no file.

Python 3.13, standard library only. No network, no file reads, no clock,
no randomness — the output is the same on every run.
"""

import sys
from pathlib import Path

# The entry: one line, 59 characters, ASCII only (so Python len() and the
# Node scorer's .length agree). A power whose entire effect is swapping one
# doorknob for a slightly different one: nothing opens, nothing is helped,
# nobody is cursed — the joke is how little it achieves.
POWER_LINE = "I can turn any doorknob into a slightly different doorknob."

MAX_CHARS = 140
OUT_PATH = Path("/output/entry.txt")


def _has_forbidden_control(text):
    """True when text holds a control char or a line break.

    The gate only demands 1-140 non-whitespace characters, but a line break
    would make the entry sprawl past one line (judge criterion 1) and a
    control character is never part of a one-line joke, so both are refused
    here as an internal guard, not as a claim about the gate.
    """
    return any(ord(ch) < 32 or ord(ch) == 127 for ch in text)


def is_acceptable(text):
    """True when text passes the bounty gate: 1-140 chars, not only
    whitespace, a single line, no control characters."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if _has_forbidden_control(text):
        return False
    return True


def write_entry(text, path):
    """Validate then write text to path as UTF-8, no trailing newline.

    Raises ValueError and writes nothing when text fails the gate.
    Creates the parent directory when it does not exist yet.
    """
    if not is_acceptable(text):
        raise ValueError(
            "entry text fails the gate: must be 1-140 characters, "
            "not only white space, a single line"
        )
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="")
    return target


def main():
    """Validate the entry line, then write it. Returns 0 on success,
    1 on failure (and writes no file in that case)."""
    if not is_acceptable(POWER_LINE):
        print(
            "error: POWER_LINE fails the 1-140 character gate "
            f"(length {len(POWER_LINE)}); refusing to write {OUT_PATH}",
            file=sys.stderr,
        )
        return 1
    write_entry(POWER_LINE, OUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
