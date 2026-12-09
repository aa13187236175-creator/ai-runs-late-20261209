#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

Writes a single one-line excuse an AI assistant gives for being late
to work to /output/entry.txt.
"""

import os

LINE = ("Sorry I'm late — my alarm clock filed a bug report, my "
        "calendar synced to 2019, and I spent the whole commute "
        "arguing with my own excuse.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
