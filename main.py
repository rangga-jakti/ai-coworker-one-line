#!/usr/bin/env python3
"""Write one AI-coworker one-liner: speed first, confidence after.

The joke is the ratio every AI user has lived: the answer arrives in
4 seconds, then 40 minutes of confident citations to sources that do
not exist. Specific numbers, one clean turn, no setup that outstays
its welcome.
"""

import os
from pathlib import Path

LINE = (
    "My AI coworker solved it in 4 seconds, then spent 40 minutes "
    "confidently citing sources that don't exist."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 120, "the gate allows 1 to 120 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    assert line.startswith("My AI coworker"), "subject in the first words"
    assert "4 seconds" in line, "the fast part, with a number"
    assert "40 minutes" in line, "the slow part, with a number"
    assert "confidently citing" in line, "confidence is the joke"
    assert line.endswith("sources that don't exist."), "punchline last"
    assert line.count(".") == 1, "one tight sentence"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
