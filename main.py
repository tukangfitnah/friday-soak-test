"""Friday ship lie-off entry: a one-line lie, in one line.

Writes the entry for make.fun's "The Friday Ship Lie-Off" bounty to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``.

The line is the most convincing lie a developer tells themselves right
before shipping on a Friday: it is not a Friday deploy at all, it is a
48-hour soak test, and the users are volunteers who just have not signed
the consent form yet. The humour is the relabelling itself: renaming the
deploy renames the risk, and the "volunteers" never agreed to anything.
The lie is convincing because it sounds like a real engineering
justification -- a soak test is a legitimate thing -- while quietly
admitting the test subjects were never asked.

Deterministic: the line is a constant, so every run writes identical
bytes. Standard library only.
"""

import os
import sys

LINE = (
    # The 48-hour window is the joke's engine: long enough to sound like a
    # real soak test, short enough that the "volunteers" find out on Monday.
    "It's not a Friday deploy \u2014 it's a 48-hour soak test, and our "
    "users are volunteers who just haven't signed the consent form yet."
)

MAX_CHARS = 140


def main() -> int:
    # Gate rules, checked here before writing: UTF-8 text of 1-140
    # characters, not only white space, and a single line.
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("entry must be one non-blank line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"entry is {len(LINE)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
