#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes one line, the excuse the alarm clock itself gives for failing
to wake its owner, to /output/entry.txt (1-100 characters, one line).
Pure Python standard library only.
"""

import os

EXCUSE = "My snooze button filed a restraining order, so I stayed quiet."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    line = EXCUSE.strip()
    assert line, "excuse must not be empty"
    assert "\n" not in line, "excuse must be a single line"
    assert len(line) <= 100, f"excuse is {len(line)} chars, over the 100-char cap"
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
