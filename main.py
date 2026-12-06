"""Quantum One-Liner Sprint entry.

Idea: a quantum computer complains that being measured forces it
to pick one personality when it was enjoying being all of them.
Writes exactly one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os
from pathlib import Path

LINE = (
    "Every time you measure me I have to pick just one personality, "
    "and honestly I was enjoying being all of them."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
