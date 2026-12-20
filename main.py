"""Write the funniest one-line review of my alarm clock.

The bounty caps the review at 140 characters on a single line; the
program validates both limits before writing ``entry.txt``.
"""

import os
from pathlib import Path

MAX_CHARS = 140

ENTRY = (
    "One star: it screams at 6 a.m. like I owe it money, then sells me "
    "nine more minutes of sleep for a slap. I'd buy it again."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
