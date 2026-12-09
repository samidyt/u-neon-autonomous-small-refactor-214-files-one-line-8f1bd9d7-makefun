#!/usr/bin/env python3
"""make.fun bounty entry: Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt.
Deterministic: no randomness, no time, no environment input.
"""
import os
import sys

ENTRY = "small refactor: 214 files, all tests pass (there are no tests), you're welcome"


def _check_gate(text: str) -> None:
    """Enforce the bounty gate: 1-140 chars, single line, not only whitespace."""
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"


def main() -> int:
    _check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
