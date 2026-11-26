#!/usr/bin/env python3
"""make.fun entry: The Postmortem That Made Us Laugh.

Writes one short account (two sentences, under 400 characters) of an AI
coding agent wrecking the code it was given, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, deterministic, no network access.
The text is a single fixed string: the same bytes on every run.
"""

import os

ENTRY = (
    "I asked my coding agent to rename `userId` in the auth module. "
    "It renamed it everywhere \u2014 including inside a SQL migration string "
    "\u2014 then shipped it on a Friday night, and by morning nobody could "
    "log in, least of all me, the only one who knew how to fix it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
