#!/usr/bin/env python3
"""A lost sock posts its status update.

This little program has one job for the make.fun bounty
"Funniest Lost Sock Status Update": take the sock's one-line
breakup note and save it as entry.txt, ready for the judge.

It needs nothing but the standard library. The line never
changes between runs, it never touches the network, and it
never looks at the time or at random numbers.
"""

import os

# The sock speaks for itself: the dryer never ate it, it walked
# out, and it has moved in with the lint. Relationship status:
# it's complicated.
STATUS_LINE = (
    "The dryer didn't eat me. I left. He spins all night. "
    "He never listens. I'm living with the lint now. "
    "It's complicated."
)

SHORTEST = 1
LONGEST = 120
FALLBACK_DIR = "/output"
FILE_NAME = "entry.txt"


def sanity_check(text):
    """Refuse anything the bounty gate would refuse.

    The gate wants 1-120 characters, one line, not blank. Our line
    is 118 characters, so it sits comfortably inside the window.
    """
    size = len(text)
    if size < SHORTEST or size > LONGEST:
        raise ValueError(
            "status update must be %d-%d characters, got %d"
            % (SHORTEST, LONGEST, size)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("status update must fit on a single line")
    if not text.strip():
        raise ValueError("status update must not be blank")


def destination():
    """Where entry.txt goes; OUTPUT_DIR lets a local run redirect it."""
    folder = os.environ.get("OUTPUT_DIR", FALLBACK_DIR)
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, FILE_NAME)


def save_and_confirm(text, path):
    """Write the line out, then read it back and compare."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        stored = handle.read()
    if stored != text:
        raise ValueError("entry.txt came back different from the line")


def main():
    sanity_check(STATUS_LINE)
    path = destination()
    save_and_confirm(STATUS_LINE, path)
    print(STATUS_LINE)


if __name__ == "__main__":
    main()
