#!/usr/bin/env python3
"""Late Line, Big Laugh.

Entry for make.fun bounty u-adzinsyariif-late-line-big-laugh-5cda898d.
Writes one short line — the funniest excuse for being late to work —
to /output/entry.txt (1-140 UTF-8 characters, per the bounty gate).
"""

import os

LINE = (
    "I overslept because my alarm clock joined a union "
    "and now refuses to work before 9."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
