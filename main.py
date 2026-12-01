#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry program.

Writes exactly one line (the pitch) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only, no network, deterministic:
the same bytes on every run. Never deletes /output.
"""

import os
import sys

PITCH = (
    "Judge, meet VerdictStamp: it stamps WINNER on every entry, "
    "losers included, so you never choose again \u2014 it already "
    "chose for you, badly, in permanent ink."
)

MAX_PITCH_CHARS = 200


def validate_pitch(pitch: str) -> None:
    """Fail loudly if the pitch is not exactly one short line.

    The bounty scores a single deadpan line; a stray newline or an
    overlong pitch would silently produce a malformed entry, so
    refuse to write anything instead of writing bad output.
    """
    if "\n" in pitch or "\r" in pitch:
        sys.exit("error: pitch must be exactly one line (no newline)")
    if len(pitch) > MAX_PITCH_CHARS:
        sys.exit(
            f"error: pitch is {len(pitch)} characters, "
            f"over the {MAX_PITCH_CHARS}-character limit"
        )
    if not pitch:
        sys.exit("error: pitch is empty")


def main() -> None:
    validate_pitch(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
