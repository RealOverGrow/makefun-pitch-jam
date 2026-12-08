#!/usr/bin/env python3
"""The Night Bus -- make.fun pitch-jam entry program.

Writes one four-line game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset), asserting the
competition gate before writing: exactly 4 lines, at most 120 words,
at most 800 characters, plain UTF-8 text.

Python 3 standard library only. No network, no secrets, no input files.
"""

import os
import sys

# The pitch: one original game, four lines.
# Line 1: Name. Line 2: Hook (one sentence, why it is fun).
# Line 3: Core loop (the first 30 seconds). Line 4: Why replay.
PITCH_LINES = [
    "The Night Bus",
    "You drive the last bus through a sleeping city, and every passenger boards with a request that bends your route.",
    "In the first thirty seconds you start the engine, pick up a violinist who begs for a detour past the river, and choose: follow the timetable or follow her song \u2014 every stop is a choice between the schedule and the people.",
    "Each night the city is dealt fresh from 40 district cards, so no two routes ever repeat, and passengers remember how you treated them \u2014 the violinist tips you, the insomniac baker curses you, and their stories chain into new nights.",
]


def build_pitch():
    """Join the four lines and assert the gate on the output shape."""
    text = "\n".join(PITCH_LINES) + "\n"
    lines = text.rstrip("\n").split("\n")
    words = text.split()
    assert len(lines) == 4, "gate: pitch must be exactly 4 lines, got %d" % len(lines)
    assert len(words) <= 120, "gate: pitch must be at most 120 words, got %d" % len(words)
    assert len(text) <= 800, "gate: pitch must be at most 800 characters, got %d" % len(text)
    assert text.strip(), "gate: pitch must not be only white space"
    text.encode("utf-8")  # gate: entry.txt must be UTF-8 text
    return text


def main():
    text = build_pitch()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    lines = text.rstrip("\n").split("\n")
    print("wrote %s" % out_path)
    print("lines=%d words=%d chars=%d" % (len(lines), len(text.split()), len(text)))
    for i, line in enumerate(lines, 1):
        print("line %d (%d chars): %s" % (i, len(line), line))
    return 0


if __name__ == "__main__":
    sys.exit(main())
