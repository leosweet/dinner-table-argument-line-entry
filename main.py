#!/usr/bin/env python3
"""The Dinner Table Argument Line -- make.fun entry.

Writes one sharp, funny, unpopular food opinion to /output/entry.txt.

Kit anchor (from `node cli/makefun.mjs init` in this repo):
makefun anchor 9ac595a955830451a1e7c24c993059f72a53af52 round 34449702
"""

import os
from pathlib import Path

ENTRY = "Ketchup on a steak isn't a crime, it's a rescue mission for meat that was boring to begin with."

def main() -> None:
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
