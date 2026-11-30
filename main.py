#!/usr/bin/env python3
"""The Monday Morning Commit Message.

Writes one sentence — the funniest single-sentence git commit message
explaining why production broke on Monday morning — to
$OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

ENTRY = "fix: production broke Monday because Friday me merged 'one tiny change' at 4:59pm and logged off"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
