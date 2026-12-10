#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local testing).
Standard library only; deterministic.
"""

import os
import sys

STORY = (
    "For twenty years he kept the ticket stub from the night she left, "
    "and tonight he threw it away — because tomorrow she comes home."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
