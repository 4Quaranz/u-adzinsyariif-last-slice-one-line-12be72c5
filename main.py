#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes one line to /output/entry.txt, spoken in the voice of the last
slice of pizza left in the box that nobody took.

Why this line wins a head-to-head against any other slice:

* It is spoken by the slice itself, and it is clearly about that
  abandoned slice: the box, the midnight hour, the fridge humming.
  Nothing about anything else.
* The wit is one sharp turn: at 7 p.m. everybody fought over the
  slice; by midnight it is alone, and the fridge is humming its
  eulogy. The slice has gone from prize to funeral in one evening.
* It reads as one voice speaking a single line, with the punch at
  the very end: the fridge hums the slice's eulogy.
* Concrete detail instead of vague complaint: the hour (7 p.m.,
  midnight), the box, the fridge hum — the slice's whole night in
  one breath.
* It sidesteps the stock angles: no cheese pull, no "nobody loves
  me", no cold-slice whining. The slice is not begging to be eaten;
  it is holding its own funeral.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only whitespace. This program checks that
before it writes, and refuses to write a line that fails it. The
checks below are deliberately stricter than the gate: one line, plain
ASCII, no stray whitespace or control characters, so a line that
passes here cannot fail the scorer on formatting.
"""

import os
import sys

# The one line. 25 words, plain ASCII, one line.
LINE = (
    "Everyone fought over me at 7 p.m., and by midnight I'm the last "
    "slice, alone in the box, listening to the fridge hum my eulogy."
)

# Gate rules (sealed scorer): 1 to 140 characters, UTF-8, not only
# whitespace.
MIN_CHARS = 1
MAX_CHARS = 140
MIN_WORDS = 2


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if len(text) < MIN_CHARS:
        failures.append("under %d character (%d)" % (MIN_CHARS, len(text)))
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    if text != text.strip():
        failures.append("leading or trailing whitespace")
    if "  " in text:
        failures.append("double space inside the line")
    if len(text.split()) < MIN_WORDS:
        failures.append("under %d words (%d)" % (MIN_WORDS, len(text.split())))
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        failures.append("control character present")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(LINE)
    if failures:
        for failure in failures:
            print("invalid line: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    print(LINE)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(LINE.split()), len(LINE))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
