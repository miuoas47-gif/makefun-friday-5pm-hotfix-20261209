#!/usr/bin/env python3
"""Friday 5 PM hotfix: the sharpest one-line commit message.

Writes exactly one line -- the git commit message for a Friday 5 PM
production hotfix -- to entry.txt in the output directory.

The line names what broke (the 5 PM deploy) and that it is fixed
(checkout is back), in the fewest hard words, with the wit drawn from
the hour itself: a Friday deploy reverted before the weekend.
"""

import os

LINE = "hotfix: revert 5pm deploy; checkout is back"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
