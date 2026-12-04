#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``). Deterministic: the same bytes on every run.
Standard library only; no network, no secrets, no reads outside the repo.
"""

import os

ENTRY = "Me and the AI That Grades My Jokes"

# The gate allows 1 to 140 characters of UTF-8 text, single line.
assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY, "entry fails the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
