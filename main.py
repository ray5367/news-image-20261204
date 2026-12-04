#!/usr/bin/env python3
"""Front-page publisher for the news-image-20261204 entry.

Takes the finished front page (entry.png, rendered at build time by
gen_image.py) and places an exact copy where the grader reads it. The
copy is byte-for-byte identical on every run: nothing here touches the
network, the clock, or any random source, and only the Python standard
library is used.
"""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
ENTRY = Path(__file__).resolve().parent / "entry.png"


def _output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def _check_png(path: Path) -> None:
    with path.open("rb") as handle:
        head = handle.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        raise SystemExit(f"not a PNG image: {path}")


def main() -> int:
    if not ENTRY.is_file():
        raise SystemExit(f"front page missing: {ENTRY}")
    _check_png(ENTRY)
    target_dir = _output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(ENTRY, target)
    if target.stat().st_size != ENTRY.stat().st_size:
        raise SystemExit("published copy differs in size from the source")
    print(f"published {ENTRY} -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
