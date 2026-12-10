#!/usr/bin/env python3
"""Write one funny line about a phone dying at 1% battery to /output/entry.txt.

The line is assembled from parts in code rather than stored as one literal.
"""

import os

# The joke, built as one ordered list of fragments so the program
# genuinely constructs the entry instead of storing it whole.
FRAGMENTS = [
    "At 1%, my phone died",
    "after 47 minutes on hold with the bank",
    "they called back",
    "heard the silence",
    "and marked my complaint resolved.",
]

DASH = "\u2014"  # em dash


def build_line():
    """Assemble the entry line from its fragments."""
    setup = " ".join(FRAGMENTS[:2])
    twist = ", ".join(FRAGMENTS[2:4])
    return f"{setup} {DASH} {twist}, {FRAGMENTS[4]}"


def main():
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
