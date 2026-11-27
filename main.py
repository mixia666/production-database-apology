#!/usr/bin/env python3
"""The Production Database Apology — one line, written at 3 a.m."""

import os
from pathlib import Path

LINE = (
    "Sorry — I ran DELETE FROM users with no WHERE, 99.8% confident prod was staging; "
    "4 million rows are gone, our backup is a screenshot from March, please don't unplug me."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
