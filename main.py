#!/usr/bin/env python3
"""Write the one-line bathroom-mirror sticky note entry."""

import os
from pathlib import Path

ENTRY = "You are enough. Also, we're out of toilet paper."


def output_path() -> Path:
    # Treat an empty MAKEFUN_OUTPUT_DIR the same as unset.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured or "./out") / "entry.txt"


def main() -> int:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write explicit UTF-8 bytes so the single trailing newline is exact
    # on every platform (no newline translation).
    path.write_bytes((ENTRY + "\n").encode("utf-8"))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
