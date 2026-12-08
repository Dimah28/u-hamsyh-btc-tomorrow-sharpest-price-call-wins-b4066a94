#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a one-to-two sentence BTC call for tomorrow (9 December 2026)
to /output/entry.txt.

Gate (from the bounty rules): the file must be UTF-8 text of 1 to 400
characters, not only whitespace. The program is deterministic and uses
only the Python standard library.

The call, 268 characters — direction, catalyst, exact invalidation:
  Tomorrow BTC climbs toward $48,100: the Fed's expected 25bp hike to
  4.00-4.25% is already priced in, so a dovish dot plot and Warsh's
  press conference let the oversold bounce off the $41,000 December 5
  low keep running. The call is dead on a daily close below $45,000.

Levels grounded in the live market at build time (8 Dec 2026, 00:04 UTC):
BTC $47,434 (+2.29% in 24h, CoinGecko), recovering from the $41,000
December 5 low; the Fed announces its rate decision on 9 December at
19:00 UTC, a 25bp hike to 4.00-4.25% expected, with the dot plot and
Chair Warsh's press conference at 19:30 UTC. Resistance near $48,100,
support near $45,000.
"""

import os
import sys

ENTRY = (
    "Tomorrow BTC climbs toward $48,100: the Fed's expected 25bp hike "
    "to 4.00-4.25% is already priced in, so a dovish dot plot and "
    "Warsh's press conference let the oversold bounce off the $41,000 "
    "December 5 low keep running. The call is dead on a daily close "
    "below $45,000."
)

MIN_CHARS = 1
MAX_CHARS = 400


def validate_entry(text):
    """Check the entry against the bounty gate. Returns an error string or None.

    The gate is exact: 1-400 characters, not only whitespace.
    """
    if not isinstance(text, str):
        return "entry must be a string"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry must be %d-%d characters, got %d" % (
            MIN_CHARS, MAX_CHARS, len(text))
    if text.strip() == "":
        return "entry must not be only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    error = validate_entry(ENTRY)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file's character count must equal the
    # entry's character count, so the gate sees exactly 268 characters.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back guard: the file on disk must be byte-identical to the
    # entry, so a partial write can never silently pass the gate.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            print("invalid entry: written file differs from ENTRY",
                  file=sys.stderr)
            return 1
    print("wrote %d characters to %s" % (len(ENTRY), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
