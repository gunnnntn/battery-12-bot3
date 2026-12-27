#!/usr/bin/env python3
"""One-line excuse from a phone dying at 12 percent (make.fun entry).

Writes a single UTF-8 line plus a trailing newline to
/output/entry.txt, falling back to $MAKEFUN_OUTPUT_DIR/entry.txt and
then ./entry.txt for local runs.
"""

import os
from pathlib import Path

LINE = "You spent my last 12% watching a video called 'How to Save Battery.'"


def target() -> Path:
    graded = Path("/output")
    if graded.is_dir() and os.access(graded, os.W_OK):
        return graded / "entry.txt"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert LINE.strip()
    path = target()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
