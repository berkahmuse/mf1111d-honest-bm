#!/usr/bin/env python3
"""The Honest Excuse: one line for the boss, written deterministically.

Theme: checking one tiny thing that explodes into a rabbit hole the
speaker dug themselves -- a small fix that opens a bigger problem.
"""

import os

# First draft: the comma that was sitting on a wrong total.
LINE = (
    "I only went in to fix a comma; the comma was sitting on a wrong "
    "total, and I resurfaced at 2 a.m. having rebuilt the report and "
    "questioned my career."
)


def output_path() -> str:
    """Prefer the harness path, fall back to a local ./output directory."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
