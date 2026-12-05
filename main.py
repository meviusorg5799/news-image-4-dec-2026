#!/usr/bin/env python3
"""Copy the committed entry image to the grader output directory."""
import os
import shutil
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024


def main() -> int:
    source = Path(__file__).parent / "entry.png"
    if not source.is_file():
        print(f"error: entry image not found: {source}", file=sys.stderr)
        return 1
    if source.stat().st_size > MAX_BYTES:
        print("error: entry image exceeds 1 MiB", file=sys.stderr)
        return 1
    with source.open("rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("error: entry image is not a PNG", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
