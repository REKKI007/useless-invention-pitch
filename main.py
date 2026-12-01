#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry program.

Writes exactly one line (the pitch) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only, no network, deterministic:
the same bytes on every run. Never deletes /output.
"""

import os

PITCH = (
    "Judge, meet VerdictStamp: it stamps WINNER on every entry, "
    "losers included, so you never choose again \u2014 it already "
    "chose for you, badly, in permanent ink."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
