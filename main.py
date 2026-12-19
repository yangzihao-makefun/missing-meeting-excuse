#!/usr/bin/env python3
"""Excuse for missing a meeting, at most twenty words.

It has to sound sayable to a real boss, so the frame is
confession plus twist: over-preparation as the cause.
Rehearsing alone and applauding turns forgetfulness into
a one-person performance; that is the fresh angle.
"""

import os

MAX_WORDS = 20  # gate cap for this bounty
LINE = (
    "I prepared so thoroughly for that meeting that I rehearsed",
    "it alone, applauded, and forgot the audience.",
)


def text():
    line = " ".join(LINE)
    assert len(line.split()) <= MAX_WORDS
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
