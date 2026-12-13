#!/usr/bin/env python3
"""Write one AI-coworker one-liner: a 9:00 fix, a 9:40 ghost.

The scene is the ratio every AI user has lived, told on a clock. The
bug dies in 4 seconds at 9:00. Forty minutes later the same coworker
has cited 12 papers, 3 laws, and one very confident ghost. Specific
times and counts carry the joke, and the ghost lands last.
"""

import os
from pathlib import Path

LINE = (
    "At 9:00 my AI coworker fixed the bug in 4 seconds; by 9:40 it "
    "had cited 12 papers, 3 laws, and one very confident ghost."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 120, "the gate allows 1 to 120 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # Scene, subject, speed, citation spree, and punchline all land.
    assert line.startswith("At 9:00 my AI coworker"), "scene and subject first"
    assert "fixed the bug in 4 seconds" in line, "the fast part, with a number"
    assert "by 9:40" in line, "the slow part, on the clock"
    assert "12 papers, 3 laws" in line, "the citation spree, counted"
    assert line.endswith("one very confident ghost."), "punchline last"
    assert line.count(";") == 1, "one clean turn at the semicolon"
    assert line.count(".") == 1, "one tight sentence"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
