#!/usr/bin/env python3
"""One-Line Memecoin Pitch: $LASTSLICE.

Writes a single invented-memecoin pitch (one sentence, max 160 chars)
to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure Python standard library only.
"""

import os

PITCH = "$LASTSLICE \u2014 the only memecoin with a hard cap of one slice, already eaten by the dev, now trading purely on the memory of how good it was."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
