#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line cheeseburger recipe to entry.txt.

Classic fast-food build only: plain bun, thin beef patty, American
cheese, pickle chips, diced onion, ketchup, mustard, wrapped briefly
so the bun steams soft around the melted cheese.
"""

import os
import sys

LINE = (
    "Toast plain bun; press 45g beef patty thin on hot griddle, "
    "salt, flip, melt American cheese, add 2 pickle chips, diced "
    "onion, ketchup, mustard zigzag; wrap 60s."
)


def check(line):
    if not 1 <= len(line) <= 160:
        raise ValueError("line must be 1-160 characters")
    if line != line.strip():
        raise ValueError("line must not start or end with a space")
    for ch in line:
        if not 32 <= ord(ch) <= 126:
            raise ValueError("line must be printable ASCII, one line")
    for word in ("bun", "patty", "cheese", "pickle", "onion",
                 "ketchup", "mustard"):
        if word not in line.lower():
            raise ValueError("classic ingredient missing: " + word)


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    data = LINE.encode("ascii")
    if len(data) != len(LINE):
        raise ValueError("line must encode as plain ASCII bytes")
    with open(tmp_path, "wb") as fh:
        fh.write(data)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    if os.stat(path).st_mode & 0o777 != 0o644:
        raise ValueError("entry.txt must land with mode 0644")
    return 0


if __name__ == "__main__":
    sys.exit(main())
