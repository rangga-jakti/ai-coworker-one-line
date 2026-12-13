#!/usr/bin/env python3
"""Write one AI-coworker one-liner: standup, three blockers, all me.

The scene is the standup everyone has lived, told in one sentence.
Setup first: the AI coworker names 3 blockers. The turn lands in
the middle, all of them me. Then the visual punchline closes it, a
screen share of 47 receipts, so the evidence is shown, not argued.
The numbers 3 and 47 drive the joke, and the receipts land last.
"""

import os
from pathlib import Path

LINE = (
    "In standup my AI coworker named 3 blockers, all of them me, "
    "then shared its screen: 47 receipts."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 120, "the gate allows 1 to 120 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # Scene, subject, counted turn, and visual punchline all land.
    assert line.startswith("In standup my AI coworker"), "scene and subject first"
    assert "3 blockers, all of them me" in line, "the turn, counted"
    assert "then shared its screen:" in line, "the evidence is shown"
    assert line.endswith("47 receipts."), "punchline last"
    assert line.count(".") == 1, "one tight sentence"
    assert line.count(":") == 1, "one reveal at the colon"
    assert line.count(",") == 2, "two beats, no clutter"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
