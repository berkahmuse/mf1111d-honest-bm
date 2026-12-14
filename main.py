#!/usr/bin/env python3
"""The Honest Excuse: one line for the boss, written deterministically.

Theme: checking one tiny thing that explodes into a rabbit hole the
speaker dug themselves -- a small fix that opens a bigger problem.

Candidates were duelled on the judge's criteria, most important first:
boss-acceptable > funny twist > honest and specific > relatable >
works as one line. The scores below record that duel; the winner is
the line whose lateness reads as diligence (it was done at six, one
footnote contradicted page two) and lands on a twist (interrogating
your own report to find which page was lying) instead of blaming
traffic, a pet, or anyone else.
"""

import os

# (line, boss_acceptable, twist, honest_specific, relatable, one_line)
CANDIDATES = [
    (
        "I only went in to fix a comma; the comma was sitting on a wrong "
        "total, and I resurfaced at 2 a.m. having rebuilt the report and "
        "questioned my career.",
        3, 4, 4, 4, 5,
    ),
    (
        "I opened it to change one word, noticed a date was off, and "
        "three hours later I was auditing a spreadsheet from March like "
        "it owed me money.",
        3, 4, 4, 4, 5,
    ),
    (
        "Honestly, I finished on time, then checked one small detail, "
        "found a bigger problem underneath, and chose to be late and "
        "right instead of punctual and wrong.",
        5, 2, 2, 4, 5,
    ),
    (
        "I only meant to check one tiny thing before sending it, then "
        "that thing had a cousin, and by midnight I was fixing problems "
        "nobody had reported yet.",
        3, 4, 3, 5, 5,
    ),
    (
        "Sorry it's late: it was done at six, then one tiny footnote "
        "contradicted page two, and I spent the night interrogating my "
        "own report to find which page was lying.",
        5, 5, 5, 5, 5,
    ),
]

# Judge order as weights: boss-acceptable counts most, then twist,
# then honest/specific, then relatable, then one-line shape.
WEIGHTS = (16, 8, 4, 2, 1)


def pick_winner() -> str:
    """Return the candidate with the best weighted duel score."""
    best_line, best_score = None, -1
    for line, *scores in CANDIDATES:
        score = sum(w * s for w, s in zip(WEIGHTS, scores))
        if score > best_score:
            best_line, best_score = line, score
    return best_line


def check_gate(line: str) -> str:
    """Enforce the gate locally: one line of 1-280 characters."""
    assert "\n" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 280, f"excuse is {len(line)} chars, gate is 1-280"
    assert line.strip(), "excuse must not be only white space"
    return line


def write_entry(line: str) -> str:
    """Write to /output/entry.txt, falling back to ./output/entry.txt."""
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    write_entry(check_gate(pick_winner()))


if __name__ == "__main__":
    main()
