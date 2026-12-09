#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line - make.fun entry.

Writes one commit-message line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""
import os

ENTRY = "refactor: renamed one variable across 214 files, 0 tests broke, 1 reviewer approved, it was me"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
