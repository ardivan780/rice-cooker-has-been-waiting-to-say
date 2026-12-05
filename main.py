#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say - entrypoint.

Copies the pre-written entry line (entry.txt, next to this file) to the
grader's output directory as entry.txt. Nothing else runs; nothing is
written into the repository. The entrypoint copies only — it never
generates, fetches, or transforms the text.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    stripped = text.strip()
    if not stripped or len(stripped) > 140:
        raise SystemExit("entry.txt must be 1-140 non-blank characters")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
